from pathlib import Path
root = Path('/home/user/marketplace/backend/src/main/java/com/marketflow')
(root/'model').mkdir(parents=True, exist_ok=True)
(root/'repository').mkdir(parents=True, exist_ok=True)
(root/'service').mkdir(parents=True, exist_ok=True)
(root/'controller').mkdir(parents=True, exist_ok=True)
(root/'dto').mkdir(parents=True, exist_ok=True)
(root/'config').mkdir(parents=True, exist_ok=True)

(root/'MarketflowApplication.java').write_text(r"""package com.marketflow;

import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;

@SpringBootApplication
public class MarketflowApplication {
    public static void main(String[] args) {
        SpringApplication.run(MarketflowApplication.class, args);
    }
}
""")

(root/'model/Product.java').write_text(r"""package com.marketflow.model;

import javax.persistence.*;
import java.math.BigDecimal;
import java.time.OffsetDateTime;
import java.util.UUID;

@Entity
@Table(name = "products")
public class Product {
    @Id
    @GeneratedValue
    private UUID id;

    @Column(nullable = false, length = 200)
    private String title;

    @Column(nullable = false, columnDefinition = "TEXT")
    private String description;

    @Column(nullable = false, length = 120)
    private String category;

    @Column(name = "price_inr", nullable = false, precision = 12, scale = 2)
    private BigDecimal priceInr;

    @Column(nullable = false)
    private Integer stock;

    @Column(name = "image_url", nullable = false, columnDefinition = "TEXT")
    private String imageUrl;

    @Column(nullable = false, length = 120)
    private String seller;

    @Column(nullable = false, length = 120)
    private String location;

    @Column(nullable = false, length = 30)
    private String condition;

    @Column(nullable = false)
    private Integer version = 1;

    @Column(nullable = false)
    private Boolean active = true;

    @Column(name = "created_at", nullable = false)
    private OffsetDateTime createdAt = OffsetDateTime.now();

    @Column(name = "updated_at", nullable = false)
    private OffsetDateTime updatedAt = OffsetDateTime.now();

    public Product() {}

    public Product(String title, String description, String category, BigDecimal priceInr, Integer stock,
                   String imageUrl, String seller, String location, String condition) {
        this.title = title;
        this.description = description;
        this.category = category;
        this.priceInr = priceInr;
        this.stock = stock;
        this.imageUrl = imageUrl;
        this.seller = seller;
        this.location = location;
        this.condition = condition;
    }

    @PreUpdate
    public void onUpdate() { this.updatedAt = OffsetDateTime.now(); }

    public UUID getId() { return id; }
    public void setId(UUID id) { this.id = id; }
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
    public Integer getVersion() { return version; }
    public void setVersion(Integer version) { this.version = version; }
    public Boolean getActive() { return active; }
    public void setActive(Boolean active) { this.active = active; }
    public OffsetDateTime getCreatedAt() { return createdAt; }
    public OffsetDateTime getUpdatedAt() { return updatedAt; }
}
""")

(root/'repository/ProductRepository.java').write_text(r"""package com.marketflow.repository;

import com.marketflow.model.Product;
import org.springframework.data.jpa.repository.JpaRepository;
import java.util.List;
import java.util.UUID;

public interface ProductRepository extends JpaRepository<Product, UUID> {
    List<Product> findByActiveTrue();
}
""")
print('model')
