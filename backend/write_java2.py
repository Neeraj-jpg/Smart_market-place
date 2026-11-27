from pathlib import Path
root = Path('/home/user/marketplace/backend/src/main/java/com/marketflow')

(root/'dto/ProductRequest.java').write_text(r"""package com.marketflow.dto;

import javax.validation.constraints.*;
import java.math.BigDecimal;

public class ProductRequest {
    @NotBlank private String title;
    @NotBlank private String description;
    @NotBlank private String category;
    @NotNull @DecimalMin("0.0") private BigDecimal priceInr;
    @NotNull @Min(0) private Integer stock;
    @NotBlank private String imageUrl;
    @NotBlank private String seller;
    @NotBlank private String location;
    @NotBlank private String condition;

    public String getTitle() { return title; }
    public void setTitle(String title) { this.title = title; }
    public String getDescription() { return description; }
    public void setDescription(String description) { this.description = description; }
    public String getCategory() { return category; }
    public void setCategory(String category) { this.category = category; }
    public BigDecimal getPriceInr() { return priceInr; }
    public void setPriceInr(BigDecimal priceInr) { this.priceInr = priceInr; }
    public Integer getStock() { return stock; }
    public void setStock(Integer stock) { this.stock = stock; }
    public String getImageUrl() { return imageUrl; }
    public void setImageUrl(String imageUrl) { this.imageUrl = imageUrl; }
    public String getSeller() { return seller; }
    public void setSeller(String seller) { this.seller = seller; }
    public String getLocation() { return location; }
    public void setLocation(String location) { this.location = location; }
    public String getCondition() { return condition; }
    public void setCondition(String condition) { this.condition = condition; }
}
""")

(root/'dto/ScanRequest.java').write_text(r"""package com.marketflow.dto;

public class ScanRequest {
    private String category = "Laptops";
    private int maxPriceInr = 60000;
    private boolean inStockOnly = true;
    private int blockSize = 4;
    private int processors = 4;

    public String getCategory() { return category; }
    public void setCategory(String category) { this.category = category; }
    public int getMaxPriceInr() { return maxPriceInr; }
    public void setMaxPriceInr(int maxPriceInr) { this.maxPriceInr = maxPriceInr; }
    public boolean isInStockOnly() { return inStockOnly; }
    public void setInStockOnly(boolean inStockOnly) { this.inStockOnly = inStockOnly; }
    public int getBlockSize() { return blockSize; }
    public void setBlockSize(int blockSize) { this.blockSize = blockSize; }
    public int getProcessors() { return processors; }
    public void setProcessors(int processors) { this.processors = processors; }
}
""")

(root/'dto/ScanResponse.java').write_text(r"""package com.marketflow.dto;

import java.util.List;
import java.util.Map;

public class ScanResponse {
    private Map<String, Object> metrics;
    private List<String> expectedIds;
    private List<String> observedIds;
    private boolean correct;
    private Map<String, String> assumptions;

    public ScanResponse(Map<String, Object> metrics, List<String> expectedIds, List<String> observedIds,
                        boolean correct, Map<String, String> assumptions) {
        this.metrics = metrics;
        this.expectedIds = expectedIds;
        this.observedIds = observedIds;
        this.correct = correct;
        this.assumptions = assumptions;
    }

    public Map<String, Object> getMetrics() { return metrics; }
    public List<String> getExpectedIds() { return expectedIds; }
    public List<String> getObservedIds() { return observedIds; }
    public boolean isCorrect() { return correct; }
    public Map<String, String> getAssumptions() { return assumptions; }
}
""")

(root/'service/BaselineScanService.java').write_text(r"""package com.marketflow.service;

import com.marketflow.dto.ScanRequest;
import com.marketflow.dto.ScanResponse;
import com.marketflow.model.Product;
import com.marketflow.repository.ProductRepository;
import org.springframework.stereotype.Service;

import java.util.*;

@Service
public class BaselineScanService {
    private final ProductRepository productRepository;

    public BaselineScanService(ProductRepository productRepository) {
        this.productRepository = productRepository;
    }

    public ScanResponse runScan(ScanRequest req) {
        List<Product> products = productRepository.findByActiveTrue();
        int blockSize = Math.max(1, req.getBlockSize());
        int processors = Math.max(1, req.getProcessors());

        List<String> observed = new ArrayList<>();
        long comparisons = 0;
        long fieldAccesses = 0;
        long t0 = System.nanoTime();
        for (Product p : products) {
            fieldAccesses++; comparisons++;
            boolean catOk = "All".equalsIgnoreCase(req.getCategory()) || req.getCategory().equalsIgnoreCase(p.getCategory());
            fieldAccesses++; comparisons++;
            boolean stockOk = !req.isInStockOnly() || p.getStock() > 0;
            fieldAccesses++; comparisons++;
            boolean priceOk = p.getPriceInr().intValue() <= req.getMaxPriceInr();
            if (catOk && stockOk && priceOk) {
                observed.add(p.getId().toString());
            }
        }
        long t1 = System.nanoTime();

        List<String> expected = oracle(products, req);
        boolean correct = expected.equals(observed);
        long blockTransfers = (long) Math.ceil(products.size() / (double) blockSize);
        long work = comparisons;
        long span = 3L * (long) Math.ceil(products.size() / (double) processors) + (processors > 1 ? (long) Math.ceil(Math.log(processors) / Math.log(2)) : 0);
        double speedup = span == 0 ? 1.0 : (double) work / span;

        Map<String, Object> metrics = new LinkedHashMap<>();
        metrics.put("n", products.size());
        metrics.put("matches", observed.size());
        metrics.put("comparisons", comparisons);
        metrics.put("fieldAccesses", fieldAccesses);
        metrics.put("blockTransfers", blockTransfers);
        metrics.put("blockSize", blockSize);
        metrics.put("processors", processors);
        metrics.put("ramTimeMs", (t1 - t0) / 1_000_000.0);
        metrics.put("work", work);
        metrics.put("span", span);
        metrics.put("parallelSpeedupIdeal", Math.round(speedup * 100.0) / 100.0);

        Map<String, String> assumptions = new LinkedHashMap<>();
        assumptions.put("ram", "3 predicate checks per record (category, stock, price).");
        assumptions.put("externalMemory", "Contiguous scan; block transfers = ceil(N/B).");
        assumptions.put("workSpan", "Ideal PRAM: work=3N, span=3*ceil(N/p)+ceil(log2(p)).");
        assumptions.put("cacheOblivious", "Sequential scan is asymptotically optimal at Theta(N/B).");

        return new ScanResponse(metrics, expected, observed, correct, assumptions);
    }

    private List<String> oracle(List<Product> products, ScanRequest req) {
        List<String> ids = new ArrayList<>();
        for (Product p : products) {
            boolean catOk = "All".equalsIgnoreCase(req.getCategory()) || req.getCategory().equalsIgnoreCase(p.getCategory());
            boolean stockOk = !req.isInStockOnly() || p.getStock() > 0;
            boolean priceOk = p.getPriceInr().intValue() <= req.getMaxPriceInr();
            if (catOk && stockOk && priceOk) ids.add(p.getId().toString());
        }
        return ids;
    }
}
""")
print('svc')
