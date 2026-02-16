package com.cogence.statementprocessing.service

import org.springframework.stereotype.Service

@Service
class StatementService {

    // Mock data for demonstration
    private val statements = mutableListOf(
        "Statement 1: January 2026",
        "Statement 2: February 2026"
    )

    fun getAllStatements(): List<String> {
        return statements
    }

    fun getStatementById(id: String): Map<String, Any> {
        return mapOf(
            "id" to id,
            "statement" to "Statement details for ID: $id",
            "status" to "processed",
            "timestamp" to System.currentTimeMillis()
        )
    }

    fun processStatement(statement: Map<String, Any>): Map<String, Any> {
        val statementId = statement["id"]?.toString() ?: "unknown"
        val content = statement["content"]?.toString() ?: "No content provided"
        
        // Simulate processing logic
        val processedResult = mapOf(
            "id" to statementId,
            "originalContent" to content,
            "processedContent" to content.uppercase(),
            "status" to "successfully processed",
            "timestamp" to System.currentTimeMillis(),
            "processingTime" to "${(10..100).random()}ms"
        )
        
        return processedResult
    }
}
