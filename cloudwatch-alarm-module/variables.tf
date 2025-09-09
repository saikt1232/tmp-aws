variable "alarm_name" {
  description = "The name of the CloudWatch alarm."
  type        = string
}

variable "comparison_operator" {
  description = "The arithmetic operation to use when comparing the specified statistic and threshold."
  type        = string
}

variable "evaluation_periods" {
  description = "The number of periods over which data is compared to the specified threshold."
  type        = number
}

variable "metric_name" {
  description = "The name for the alarm's associated metric."
  type        = string
}

variable "namespace" {
  description = "The namespace for the alarm's associated metric."
  type        = string
}

variable "period" {
  description = "The period in seconds over which the specified statistic is applied."
  type        = number
}

variable "statistic" {
  description = "The statistic to apply to the alarm's associated metric."
  type        = string
}

variable "threshold" {
  description = "The value against which the specified statistic is compared."
  type        = number
}

variable "dimensions" {
  description = "The dimensions for the alarm's associated metric."
  type        = map(string)
  default     = null
}

variable "actions_enabled" {
  description = "Indicates whether or not actions should be executed during any changes to the alarm's state."
  type        = bool
  default     = true
}

variable "alarm_actions" {
  description = "The list of actions to execute when this alarm transitions into an ALARM state from any other state."
  type        = list(string)
  default     = []
}

variable "ok_actions" {
  description = "The list of actions to execute when this alarm transitions into an OK state from any other state."
  type        = list(string)
  default     = []
}

variable "insufficient_data_actions" {
  description = "The list of actions to execute when this alarm transitions into an INSUFFICIENT_DATA state from any other state."
  type        = list(string)
  default     = []
}

variable "datapoints_to_alarm" {
  description = "The number of datapoints that must be breaching to trigger the alarm."
  type        = number
  default     = null
}

variable "treat_missing_data" {
  description = "Sets how to treat missing data points when evaluating the alarm."
  type        = string
  default     = "missing"
}
