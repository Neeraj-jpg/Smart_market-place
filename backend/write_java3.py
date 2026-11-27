from pathlib import Path
root = Path('/home/user/marketplace/backend/src/main/java/com/marketflow')

(root/'service/ProductService.java').write_text(r"""package com.marketflow.service;

import com.marketflow.dto.ProductRequest;
import com.marketflow.model.Product;
import com.marketflow.repository.ProductRepository;
import org.springframework.stereotype.Service;

import java.util.List;
import java.util.UUID;

@Service
public class ProductService {
    private final ProductRepository productRepository;

    public ProductService(ProductRepository productRepository) {
        this.productRepository = productRepository;
    }

    public List<Product> getActiveProducts() {
        return productRepository.findByActiveTrue();
    }

    public Product getById(UUID id) {
        return productRepository.findById(id).orElseThrow(() -> new IllegalArgumentException("Product not found: " + id));
    }

    public Product create(ProductRequest req) {
        Product p = new Product(
                req.getTitle(), req.getDescription(), req.getCategory(), req.getPriceInr(),
                req.getStock(), req.getImageUrl(), req.getSeller(), req.getLocation(), req.getCondition()
        );
        return productRepository.save(p);
    }
}
""")

(root/'controller/ProductController.java').write_text(r"""package com.marketflow.controller;

import com.marketflow.dto.ProductRequest;
import com.marketflow.model.Product;
import com.marketflow.service.ProductService;
import org.springframework.http.ResponseEntity;
import org.springframework.validation.annotation.Validated;
import org.springframework.web.bind.annotation.*;

import javax.validation.Valid;
import java.util.List;
import java.util.UUID;

@RestController
@RequestMapping("/api/products")
@Validated
public class ProductController {
    private final ProductService productService;

    public ProductController(ProductService productService) {
        this.productService = productService;
    }

    @GetMapping
    public List<Product> list() {
        return productService.getActiveProducts();
    }

    @GetMapping("/{id}")
    public Product get(@PathVariable UUID id) {
        return productService.getById(id);
    }

    @PostMapping
    public ResponseEntity<Product> create(@Valid @RequestBody ProductRequest request) {
        return ResponseEntity.ok(productService.create(request));
    }
}
""")

(root/'controller/BaselineController.java').write_text(r"""package com.marketflow.controller;

import com.marketflow.dto.ScanRequest;
import com.marketflow.dto.ScanResponse;
import com.marketflow.service.BaselineScanService;
import org.springframework.web.bind.annotation.*;

@RestController
@RequestMapping("/api/baseline")
public class BaselineController {
    private final BaselineScanService baselineScanService;

    public BaselineController(BaselineScanService baselineScanService) {
        this.baselineScanService = baselineScanService;
    }

    @PostMapping("/scan")
    public ScanResponse scan(@RequestBody ScanRequest request) {
        return baselineScanService.runScan(request);
    }
}
""")

(root/'config/WebConfig.java').write_text(r"""package com.marketflow.config;

import org.springframework.context.annotation.Configuration;
import org.springframework.web.servlet.config.annotation.CorsRegistry;
import org.springframework.web.servlet.config.annotation.WebMvcConfigurer;

@Configuration
public class WebConfig implements WebMvcConfigurer {
    @Override
    public void addCorsMappings(CorsRegistry registry) {
        registry.addMapping("/api/**")
                .allowedOriginPatterns("*")
                .allowedMethods("GET","POST","PUT","DELETE","OPTIONS")
                .allowedHeaders("*");
    }
}
""")

(root/'config/DataSeeder.java').write_text(r"""package com.marketflow.config;

import com.marketflow.model.Product;
import com.marketflow.repository.ProductRepository;
import org.springframework.boot.CommandLineRunner;
import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;

import java.math.BigDecimal;
import java.util.Arrays;

@Configuration
public class DataSeeder {
    @Bean
    CommandLineRunner seedProducts(ProductRepository repo) {
        return args -> {
            if (repo.count() > 0) return;
            repo.saveAll(Arrays.asList(
                p("SwiftBook Air 13","Lightweight laptop for programming with 16GB RAM and 512GB SSD.","Laptops",58990,7,"https://images.unsplash.com/photo-1496181133206-80ce9b88a853?auto=format&fit=crop&w=900&q=80","TechNova","Bengaluru","New"),
                p("ProBook Studio 15","Powerful laptop for video editing and software development.","Laptops",79990,4,"https://images.unsplash.com/photo-1517336714731-489689fd1ca8?auto=format&fit=crop&w=900&q=80","ComputeHub","Hyderabad","New"),
                p("BudgetBook 14","Entry level laptop for students and office work.","Laptops",34990,12,"https://images.unsplash.com/photo-1525547719571-a2d4ac8945e2?auto=format&fit=crop&w=900&q=80","ValueMart","Chennai","New"),
                p("UltraSlim Notebook 13","Thin lightweight laptop for coding travel and programming.","Laptops",54990,0,"https://images.unsplash.com/photo-1588872657578-7efd1f1555ed?auto=format&fit=crop&w=900&q=80","UrbanTech","Mumbai","New"),
                p("GameForge 16","High performance gaming laptop with RTX graphics.","Laptops",119990,3,"https://images.unsplash.com/photo-1603302576837-37561b2e2302?auto=format&fit=crop&w=900&q=80","GameZone","Pune","New"),
                p("WorkMate Desktop","Compact desktop computer for office productivity.","Desktops",45990,9,"https://images.unsplash.com/photo-1593640408182-31c70c8268f5?auto=format&fit=crop&w=900&q=80","OfficePro","Delhi","New"),
                p("TravelLite 14","Lightweight laptop for programming with long battery life.","Laptops",59990,5,"https://images.unsplash.com/photo-1593642702821-c8da6771f0c6?auto=format&fit=crop&w=900&q=80","TechNova","Bengaluru","New"),
                p("CodePad Pro 13","Portable laptop for developers with Linux support.","Laptops",62990,6,"https://images.unsplash.com/photo-1484788984921-03950022c9ef?auto=format&fit=crop&w=900&q=80","DevStore","Kochi","New"),
                p("ZenBook Lite 14","Lightweight ultrabook for programming and business travel.","Laptops",57990,8,"https://images.unsplash.com/photo-1611186871348-b1ce696e52c9?auto=format&fit=crop&w=900&q=80","ZenElectronics","Ahmedabad","New"),
                p("OfficeBasic Laptop 15","Affordable laptop for spreadsheets and browsing.","Laptops",29990,10,"https://images.unsplash.com/photo-1525547719571-a2d4ac8945e2?auto=format&fit=crop&w=900&q=80","ValueMart","Chennai","New"),
                p("CreatorBook 16","Large screen laptop for designers and programmers.","Laptops",94990,2,"https://images.unsplash.com/photo-1517336714731-489689fd1ca8?auto=format&fit=crop&w=900&q=80","CreateSpace","Mumbai","New"),
                p("MiniPC Cube","Small form factor desktop for home office.","Desktops",28990,15,"https://images.unsplash.com/photo-1587831990711-23ca6441447b?auto=format&fit=crop&w=900&q=80","OfficePro","Delhi","New"),
                p("FeatherPro 13","Lightweight laptop for programming students with fast SSD.","Laptops",49990,11,"https://images.unsplash.com/photo-1496181133206-80ce9b88a853?auto=format&fit=crop&w=900&q=80","CampusTech","Hyderabad","New"),
                p("DataStation Tower","Desktop workstation for data analysis.","Desktops",89990,1,"https://images.unsplash.com/photo-1593640408182-31c70c8268f5?auto=format&fit=crop&w=900&q=80","ComputeHub","Bengaluru","New"),
                p("CampusBook 14","Reliable laptop for college assignments and coding.","Laptops",41990,0,"https://images.unsplash.com/photo-1588872657578-7efd1f1555ed?auto=format&fit=crop&w=900&q=80","CampusTech","Hyderabad","New"),
                p("CloudBook Air 13","Lightweight laptop for programming and cloud development.","Laptops",55990,6,"https://images.unsplash.com/photo-1593642702821-c8da6771f0c6?auto=format&fit=crop&w=900&q=80","CloudGear","Pune","New"),
                p("PixelTab 11","Tablet for media consumption and note taking.","Tablets",24990,20,"https://images.unsplash.com/photo-1544244015-0df4b3ffc6b0?auto=format&fit=crop&w=900&q=80","MobileWorld","Chennai","New"),
                p("PowerLite 15","Lightweight laptop for programming with Ryzen processor.","Laptops",52990,4,"https://images.unsplash.com/photo-1484788984921-03950022c9ef?auto=format&fit=crop&w=900&q=80","TechNova","Bengaluru","New"),
                p("ExecutiveBook 14","Premium business laptop with security features.","Laptops",88990,3,"https://images.unsplash.com/photo-1611186871348-b1ce696e52c9?auto=format&fit=crop&w=900&q=80","BizTech","Delhi","New"),
                p("StudyBook Go 13","Budget lightweight laptop for programming beginners.","Laptops",39990,14,"https://images.unsplash.com/photo-1525547719571-a2d4ac8945e2?auto=format&fit=crop&w=900&q=80","ValueMart","Chennai","New")
            ));
        };
    }

    private Product p(String title, String desc, String cat, int price, int stock, String img, String seller, String loc, String cond) {
        return new Product(title, desc, cat, BigDecimal.valueOf(price), stock, img, seller, loc, cond);
    }
}
""")
print('ok')
