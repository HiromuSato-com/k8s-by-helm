output "cluster_role_arn" {
  description = "ARN of the EKS cluster IAM role"
  value       = aws_iam_role.cluster.arn
}

output "node_role_arn" {
  description = "ARN of the EKS node group IAM role"
  value       = aws_iam_role.node.arn
}

output "lb_controller_role_arn" {
  description = "ARN of the IAM role for AWS Load Balancer Controller (IRSA)"
  value       = aws_iam_role.lb_controller.arn
}
