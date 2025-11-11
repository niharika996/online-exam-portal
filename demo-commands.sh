#!/bin/bash
echo "🚀 DevOps Lab Demonstration Commands"
echo "===================================="

echo ""
echo "1. Show Project Structure:"
ls -la

echo ""
echo "2. Show Ansible Playbook:"
cat ansible/deploy.yml

echo ""
echo "3. Show Running Containers:"
docker ps

echo ""
echo "4. Test Application Health:"
curl http://localhost:5000/health

echo ""
echo "5. Show Application Logs:"
docker-compose logs --tail=5

echo ""
echo "✅ Demonstration Ready!"
echo "🌐 Application: http://localhost:5000"
echo "🔑 Login: student / password123"