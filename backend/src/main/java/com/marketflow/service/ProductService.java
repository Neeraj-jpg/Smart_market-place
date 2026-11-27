package com.marketflow.service;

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
