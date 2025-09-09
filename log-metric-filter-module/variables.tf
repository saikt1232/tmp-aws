variable "filter_name" {
  description = "The name of the metric filter."
  type        = string
}

variable "filter_pattern" {
  description = "The pattern to search for in the logs."
  type        = string
}

variable "log_group_name" {
  description = "The name of the log group to associate the filter with."
  type        = string
}

variable "metric_name" {
  description = "The name of the CloudWatch metric."
  type        = string
}

variable "metric_namespace" {
  description = "The namespace for the CloudWatch metric."
  type        = string
}
