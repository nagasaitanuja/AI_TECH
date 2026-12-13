"""
Task 3: Proposal Writer Agent
Generates 3 formal deliverables:
1. Formal Scope of Work (SOW)
2. Developer Task List & Hour Estimates
3. Client-Ready Executive Proposal
"""

def generate_full_proposal(client_name, project_name, estimated_requirements):
    """
    Synthesizes estimations into client deliverables.
    """
    total_hours = sum(r["total_hours"] for r in estimated_requirements)
    total_cost = sum(r["total_cost"] for r in estimated_requirements)
    built_in_count = sum(1 for r in estimated_requirements if r["is_built_in"])
    custom_count = len(estimated_requirements) - built_in_count

    # 1. Scope of Work (SOW) Document
    sow_lines = [
        f"# SCOPE OF WORK (SOW): {project_name.upper()}",
        f"**Client:** {client_name}",
        f"**Date:** October 2026",
        f"**Status:** Pending Human Approval",
        "\n## 1. Executive Summary",
        f"This Scope of Work details the deliverables for {project_name}. By auditing Brilliant Directories native capabilities, our team identified that {built_in_count} out of {len(estimated_requirements)} requested items can be solved via native platform settings, saving significant development expenditure.",
        "\n## 2. In-Scope Deliverables"
    ]

    for idx, r in enumerate(estimated_requirements, 1):
        tag = "[BUILT-IN CONFIGURATION]" if r["is_built_in"] else "[CUSTOM DEVELOPMENT]"
        sow_lines.append(f"### 2.{idx} {r['requirement']} {tag}")
        sow_lines.append(f"- **Implementation Strategy:** {r['solution_type']}")
        if r.get("documentation_url"):
            sow_lines.append(f"- **Platform Documentation:** {r['documentation_url']}")
        sow_lines.append(f"- **Allocated Hours:** {r['total_hours']} hrs | **Investment:** ${r['total_cost']:,.2f}")

    sow_lines.append("\n## 3. Out of Scope")
    sow_lines.append("- Any third-party telephony carrier SMS or SIP trunk fees.")
    sow_lines.append("- Custom ongoing server infrastructure maintenance not specified herein.")

    sow_document = "\n".join(sow_lines)

    # 2. Developer Task Breakdown Table
    task_lines = [
        f"# DEVELOPER TASK & ESTIMATION BREAKDOWN: {project_name.upper()}",
        "| Task ID | Requirement | Subtask | Role | Hours | Cost |",
        "|---|---|---|---|---|---|"
    ]

    task_id = 1
    for r in estimated_requirements:
        for sub in r["subtasks"]:
            task_lines.append(
                f"| T-{task_id:03d} | {r['requirement'][:30]}... | {sub['name']} | {sub['role']} | {sub['hours']} hrs | ${sub['hours']*sub['rate']:,.2f} |"
            )
            task_id += 1

    task_lines.append(f"\n**Total Project Hours:** {total_hours} hrs")
    task_lines.append(f"**Total Estimated Investment:** ${total_cost:,.2f}")
    task_table = "\n".join(task_lines)

    # 3. Client Proposal
    proposal_text = f"""# CLIENT PROPOSAL: {project_name.upper()}

**Prepared for:** {client_name}
**Prepared by:** AI Tech Solutions Consulting
**Estimated Timeline:** 2 - 4 Weeks

---

### Executive Overview
Thank you for discussing your vision with our team. We have engineered a high-efficiency delivery model that leverages Brilliant Directories' native architecture to drastically reduce custom coding hours.

### Summary Metrics
- **Total Workstreams:** {len(estimated_requirements)} Items
- **Native Platform Configurations:** {built_in_count} Items (${sum(r['total_cost'] for r in estimated_requirements if r['is_built_in']):,.2f})
- **Custom Engineering Workstreams:** {custom_count} Items (${sum(r['total_cost'] for r in estimated_requirements if not r['is_built_in']):,.2f})
- **Total Development Hours:** {total_hours} Hours
- **Total Project Fee:** ${total_cost:,.2f} USD

### Acceptance & Authorization
Nothing reaches production or is billed without written authorization.

_____________________________               _____________________________
Client Signature / Date                     Consultant Signature / Date
"""

    return {
        "sow_document": sow_document,
        "developer_task_breakdown": task_table,
        "client_proposal": proposal_text,
        "total_hours": total_hours,
        "total_cost": total_cost,
        "requirements": estimated_requirements
    }
