package com.marketflow.controller;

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
