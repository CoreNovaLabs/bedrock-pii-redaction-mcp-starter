# VPC-Private PII Redaction & AI Guard MCP Servers on AWS (EKS, ECS & Bedrock AgentCore)

> **1080p Architecture & Deployment Walkthrough (YouTube):** https://www.youtube.com/watch?v=neBN3nVZCyU


Production-ready **Kubernetes (Amazon EKS)**, **Amazon ECS Fargate (CloudFormation)**, and **Python MCP / Amazon Bedrock AgentCore** deployment templates for CoreNova's two **AWS Marketplace ContainerProducts**:

1. **CoreNova Private Document & PII Redaction MCP Server** (`$79/mo` or `$699/yr` via AWS Marketplace)
   - Offline PDF, DOCX, XLSX, PPTX, HTML, and CSV extraction + deterministic `<15ms` PII & cloud secret redaction (Luhn-validated cards, SSN, IBAN, AWS/GitHub/API keys, PEM, JWT) + RAG chunking inside your own AWS VPC.
   - **v1.1.0 Hidden-Surface Coverage**: Scans & redacts **document metadata** (`PDF /Author, /Creator, /Subject`, Office `core_properties` via `redact_metadata=true`), **DOCX headers/footers**, **PPTX speaker notes**, and **Excel `hidden` / `veryHidden` worksheets** with explicit policy control (`include_hidden_sheets=true|false` + `hidden_sheets_detected`/`hidden_sheets_skipped` audit fields).
   - ECR Image (after subscribing on AWS Marketplace): `709825985650.dkr.ecr.us-east-1.amazonaws.com/corenova-intelligence/corenova/doc-pii-mcp:1.0.0` (and `1.1.0` rolling out)
2. **CoreNova AI Guard - Prompt Injection & PII Firewall MCP Server** (`$99/mo` or `$899/yr` via AWS Marketplace)
   - Sub-15ms deterministic prompt-injection, jailbreak, and 17+ PII/secret firewall exposing REST (`/v1/guard`, `/v1/redact`, `/v1/inspect`), Bedrock AgentCore (`/ping`, `/invocations`), and Streamable HTTP MCP (`/mcp`).
   - ECR Image (after subscribing on AWS Marketplace): `709825985650.dkr.ecr.us-east-1.amazonaws.com/corenova-intelligence/corenova/ai-guard-mcp:1.0.2`

Both containers are multi-architecture (`linux/amd64` + AWS Graviton `linux/arm64`), non-root (`UID 10001`), zero-data-retention, and require **zero outbound internet egress**.

## Quick Start

1. Subscribe to either container product on AWS Marketplace:
   - [CoreNova Intelligence Limited — AWS Marketplace Seller Portfolio](https://aws.amazon.com/marketplace/seller-profile?id=seller-kbf3ztbtbdc5o)
2. Deploy to **Amazon EKS**:
   ```bash
   kubectl apply -f eks/doc-pii-mcp-deployment.yaml
   kubectl apply -f eks/ai-guard-mcp-deployment.yaml
   ```
3. Or deploy to **Amazon ECS Fargate**:
   - See `ecs/fargate-service.yaml`
4. Test via Python MCP / Bedrock pre-LLM middleware:
   ```bash
   python3 examples/mcp_bedrock_pipeline.py
   ```

## Documentation & Support
- Product Specifications: https://www.corenovacloud.com/en/products/?utm_source=github&utm_medium=readme&utm_campaign=bedrock-pii-redaction-mcp-starter
- Security Baseline & SLA: https://www.corenovacloud.com/en/security/?utm_source=github&utm_medium=readme&utm_campaign=bedrock-pii-redaction-mcp-starter
- Live Sandbox: https://guard.corenovacloud.com/?utm_source=github&utm_medium=readme&utm_campaign=bedrock-pii-redaction-mcp-starter
- Support: `support@corenovacloud.com`
