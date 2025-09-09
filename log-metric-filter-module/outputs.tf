output "metric_name" {
  description = "The name of the CloudWatch metric."
  value       = aws_cloudwatch_log_metric_filter.main.metric_transformation[0].name
}

output "metric_namespace" {
  description = "The namespace of the CloudWatch metric."
  value       = aws_cloudwatch_log_metric_filter.main.metric_transformation[0].namespace
}
