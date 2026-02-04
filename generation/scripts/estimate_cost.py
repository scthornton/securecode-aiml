#!/usr/bin/env python3
"""
SecureCode v2.1 Cost Estimator
Estimates API costs for generation phase
"""

import argparse
from typing import Dict, Tuple


class CostEstimator:
    """Estimates API costs based on token usage"""

    # Pricing (as of 2026)
    PRICING = {
        "claude-4-5": {
            "input": 0.003,  # $ per 1K tokens
            "output": 0.015,  # $ per 1K tokens
            "name": "Claude 4.5",
        },
        "gpt-5.2": {
            "input": 0.001,  # $ per 1K tokens (placeholder, adjust for actual pricing)
            "output": 0.005,  # $ per 1K tokens
            "name": "GPT-5.2",
        },
    }

    # Token estimates per framework (based on complexity)
    TOKEN_ESTIMATES = {
        "fastapi": {"input": 1500, "output": 2500},
        "next_js": {"input": 1400, "output": 2300},
        "react": {"input": 1300, "output": 2200},
        "graphql": {"input": 1400, "output": 2400},
        "sqlalchemy": {"input": 1300, "output": 2200},
        "vue_js": {"input": 1200, "output": 2000},
        "express_js": {"input": 1200, "output": 2000},
        "flask": {"input": 1200, "output": 2000},
        "spring_boot": {"input": 1400, "output": 2300},
    }

    # Framework API assignments
    FRAMEWORK_APIS = {
        "fastapi": "claude-4-5",
        "next_js": "gpt-5.2",
        "react": "gpt-5.2",
        "graphql": "claude-4-5",
        "sqlalchemy": "claude-4-5",
        "vue_js": "gpt-5.2",
        "express_js": "gpt-5.2",
        "flask": "claude-4-5",
        "spring_boot": "gpt-5.2",
    }

    # Framework counts
    FRAMEWORK_COUNTS = {
        "fastapi": 23,
        "next_js": 17,
        "react": 18,
        "graphql": 16,
        "sqlalchemy": 16,
        "vue_js": 8,
        "express_js": 31,
        "flask": 21,
        "spring_boot": 21,
    }

    @staticmethod
    def estimate_framework(
        framework: str,
        count: int = None,
    ) -> Tuple[float, Dict]:
        """Estimate cost for a single framework"""

        if framework not in CostEstimator.TOKEN_ESTIMATES:
            raise ValueError(f"Unknown framework: {framework}")

        if count is None:
            count = CostEstimator.FRAMEWORK_COUNTS.get(framework, 10)

        api = CostEstimator.FRAMEWORK_APIS[framework]
        token_est = CostEstimator.TOKEN_ESTIMATES[framework]
        pricing = CostEstimator.PRICING[api]

        # Calculate tokens
        total_input = token_est["input"] * count
        total_output = token_est["output"] * count

        # Calculate cost
        input_cost = (total_input / 1000) * pricing["input"]
        output_cost = (total_output / 1000) * pricing["output"]
        total_cost = input_cost + output_cost

        return total_cost, {
            "framework": framework,
            "api": api,
            "count": count,
            "tokens": {"input": total_input, "output": total_output},
            "cost": {"input": input_cost, "output": output_cost, "total": total_cost},
        }

    @staticmethod
    def estimate_all() -> Tuple[float, Dict]:
        """Estimate cost for all frameworks"""

        results = {
            "by_framework": [],
            "by_api": {"claude-4-5": {"cost": 0, "tokens": 0}, "gpt-5.2": {"cost": 0, "tokens": 0}},
            "total": {"cost": 0, "tokens": 0},
        }

        for framework, count in CostEstimator.FRAMEWORK_COUNTS.items():
            cost, details = CostEstimator.estimate_framework(framework, count)
            results["by_framework"].append(details)

            # Aggregate by API
            api = CostEstimator.FRAMEWORK_APIS[framework]
            results["by_api"][api]["cost"] += cost
            results["by_api"][api]["tokens"] += details["tokens"]["input"] + details["tokens"]["output"]

            # Aggregate total
            results["total"]["cost"] += cost
            results["total"]["tokens"] += details["tokens"]["input"] + details["tokens"]["output"]

        return results["total"]["cost"], results


def main():
    parser = argparse.ArgumentParser(description="SecureCode v2.1 Cost Estimator")
    parser.add_argument("--framework", type=str, default=None, help="Estimate for single framework")
    parser.add_argument("--count", type=int, default=None, help="Override example count")

    args = parser.parse_args()

    if args.framework:
        cost, details = CostEstimator.estimate_framework(args.framework, args.count)
        print(f"Cost Estimate for {args.framework}")
        print(f"{'='*60}")
        print(f"API: {details['api']}")
        print(f"Examples: {details['count']}")
        print(f"Input tokens: {details['tokens']['input']:,}")
        print(f"Output tokens: {details['tokens']['output']:,}")
        print(f"Total tokens: {details['tokens']['input'] + details['tokens']['output']:,}")
        print(f"Input cost: ${details['cost']['input']:.2f}")
        print(f"Output cost: ${details['cost']['output']:.2f}")
        print(f"Total cost: ${details['cost']['total']:.2f}")
    else:
        total_cost, results = CostEstimator.estimate_all()

        print("SecureCode v2.1 Cost Estimation")
        print(f"{'='*60}")
        print(f"Total examples: {sum(CostEstimator.FRAMEWORK_COUNTS.values())}")
        print(f"Total tokens: {results['total']['tokens']:,}")
        print(f"Total cost: ${results['total']['cost']:.2f}")

        print(f"\n{'='*60}")
        print("By Framework:")
        print(f"{'='*60}")
        for details in sorted(results["by_framework"], key=lambda x: x["cost"]["total"], reverse=True):
            print(
                f"{details['framework']:15s} | "
                f"{details['count']:2d} ex | "
                f"{details['api']:12s} | "
                f"${details['cost']['total']:7.2f}"
            )

        print(f"\n{'='*60}")
        print("By API:")
        print(f"{'='*60}")
        for api, data in results["by_api"].items():
            print(f"{api:15s} | ${data['cost']:7.2f} | {data['tokens']:,} tokens")

        print(f"\n{'='*60}")
        print("Summary:")
        print(f"{'='*60}")
        print(f"Total cost: ${results['total']['cost']:.2f}")
        print(f"Average cost per example: ${results['total']['cost'] / sum(CostEstimator.FRAMEWORK_COUNTS.values()):.2f}")


if __name__ == "__main__":
    main()
