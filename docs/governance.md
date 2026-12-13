# Architecture governance

Architecture changes should be proposed through pull requests, accompanied by model updates and BDD-style tests. Reviewers assess intent, data classification, dependency boundaries, and exceptions. CI validates models but does not inspect deployed infrastructure. Document approved exceptions as decision records with owners and expiry dates.
