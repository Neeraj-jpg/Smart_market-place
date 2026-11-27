package com.marketflow.service;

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
