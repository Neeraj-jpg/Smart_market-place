package com.marketflow.dto;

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
