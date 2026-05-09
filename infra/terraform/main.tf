terraform {
  required_version = ">= 1.5.0"
}

variable "project_name" {
  default = "astramloops"
}

resource "null_resource" "deployment_plan" {
  provisioner "local-exec" {
    command = "echo Deploy ${var.project_name} to a managed container platform"
  }
}
