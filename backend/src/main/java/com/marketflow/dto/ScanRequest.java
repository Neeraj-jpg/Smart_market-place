package com.marketflow.dto;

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
