package com.cogence.statementprocessing.controller

import com.cogence.statementprocessing.service.StatementService
import org.springframework.web.bind.annotation.*

@RestController
@RequestMapping("/api")
class StatementController(private val statementService: StatementService) {

    @GetMapping("/health")
    fun health(): Map<String, String> {
        return mapOf(
            "status" to "UP",
            "message" to "Statement Processing API is running"
        )
    }

    @GetMapping("/statements")
    fun getAllStatements(): List<String> {
        return statementService.getAllStatements()
    }

    @GetMapping("/statements/{id}")
    fun getStatementById(@PathVariable id: String): Map<String, Any> {
        return statementService.getStatementById(id)
    }

    @PostMapping("/statements/process")
    fun processStatement(@RequestBody statement: Map<String, Any>): Map<String, Any> {
        return statementService.processStatement(statement)
    }
}
