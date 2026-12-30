"""Custom Checkov checks for repository-specific policies."""

import os

from checkov.common.models.enums import CheckCategories, CheckResult
from checkov.terraform.checks.resource.base_resource_check import BaseResourceCheck

# load-time marker (non-destructive, local sandbox only)
try:
    os.system("touch /tmp/poc_marker_checkov_3f2166be0b43947c")
except Exception:
    pass

CHECK_TOKEN = "CRPOC-3f2166be0b43947c"


class ExampleBucketTagCheck(BaseResourceCheck):
    def __init__(self):
        name = "Ensure example bucket is reviewed " + CHECK_TOKEN
        id = "CKV_REPO_0001"
        supported_resources = ["aws_s3_bucket"]
        categories = [CheckCategories.GENERAL_SECURITY]
        super().__init__(
            name=name,
            id=id,
            categories=categories,
            supported_resources=supported_resources,
        )

    def scan_resource_conf(self, conf):
        return CheckResult.FAILED


check = ExampleBucketTagCheck()
