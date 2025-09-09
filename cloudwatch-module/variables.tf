variable "dashboard_name" {
  description = "The name of the CloudWatch dashboard."
  type        = string
}

variable "dashboard_body" {
  description = "The detailed configuration of the dashboard in JSON format."
  type        = string
}
