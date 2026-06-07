variable "resource_group_name" {
  description = "The name of the Azure Resource Group to create."
  type        = string
  default     = "teampulse-rg"
}

variable "location" {
  description = "The Azure region where the Resource Group will be created."
  type        = string
  default     = "East US"
}

variable "tags" {
  description = "Tags to apply to the Azure Resource Group."
  type        = map(string)
  default = {
    environment = "dev"
    project     = "teampulse"
  }
}
