# Named function
def calculate_gst(amount):
    return amount * 0.18


# Lambda function
gst_lambda = lambda amount: amount * 0.18

service_bill = 5000

print("Named Function GST:", calculate_gst(service_bill))
print("Lambda Function GST:", gst_lambda(service_bill))