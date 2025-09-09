resource "aws_cloudwatch_log_metric_filter" "main" {
  name           = var.filter_name
  pattern        = var.filter_pattern
  log_group_name = var.log_group_name

  metric_transformation {
    name      = var.metric_name
    namespace = var.metric_namespace
    value     = "1"
  }
}
