# Terraform CloudWatch Dashboard Module

This Terraform module creates a CloudWatch dashboard.

## Usage

```hcl
module "cloudwatch_dashboard" {
  source = "./cloudwatch-module"

  dashboard_name = "my-dashboard"
  dashboard_body = file("dashboard.json")
}
```

## Inputs

| Name             | Description                                                 | Type   | Default | Required |
| ---------------- | ----------------------------------------------------------- | ------ | ------- | :------: |
| `dashboard_name` | The name of the CloudWatch dashboard.                       | `string` | n/a     |   yes    |
| `dashboard_body` | The detailed configuration of the dashboard in JSON format. | `string` | n/a     |   yes    |

## Outputs

| Name             | Description                           |
| ---------------- | ------------------------------------- |
| `dashboard_arn`  | The ARN of the CloudWatch dashboard.  |
| `dashboard_name` | The name of the CloudWatch dashboard. |
