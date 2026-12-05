if [ -r /application1/service_account.json ]; then
    echo "KEY AVAILABLE"
else
    echo "KEY NOT AVAILABLE OR NOT READABLE"
fi
