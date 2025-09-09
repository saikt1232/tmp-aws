import json
import os
import time
import uuid
import boto3

cloudwatch = boto3.client('cloudwatch')

def lambda_handler(event, context):
    start_ms = int(time.time() * 1000)
    request_id = str(uuid.uuid4())
    environment = os.getenv("ENVIRONMENT", "dev")

    try:
        # For API Gateway proxy integration, body is event.get('body')
        body = event.get('body') if isinstance(event, dict) else None
        
        # Parse JSON body
        parsed_body = {}
        if body:
            try:
                # API Gateway may pass the body as a string
                if isinstance(body, str):
                    parsed_body = json.loads(body)
                # Or it might already be a dict (e.g., when testing locally)
                elif isinstance(body, dict):
                    parsed_body = body
            except json.JSONDecodeError:
                # Handle cases where body is not valid JSON
                pass # Or log a warning

        payload_size = len(body.encode('utf-8')) if body else 0

        # Check for anomaly conditions
        anomaly_detected = False
        if parsed_body.get('vendor') and parsed_body.get('type') == 'error':
            anomaly_detected = True

        # Simulate some work (remove or adjust)
        # time.sleep(0.01)

        duration_ms = int(time.time() * 1000) - start_ms

        emf = {
            "_aws": {
                "Timestamp": int(time.time() * 1000),
                "CloudWatchMetrics": [
                    {
                        "Namespace": "MyApp/API",
                        "Dimensions": [["Route", "Environment"]],
                        "Metrics": [
                            {"Name": "request_count", "Unit": "Count"},
                            {"Name": "request_latency_ms", "Unit": "Milliseconds"},
                            {"Name": "payload_size_bytes", "Unit": "Bytes"}
                        ]
                    }
                ]
            },
            "request_count": 1,
            "request_latency_ms": duration_ms,
            "payload_size_bytes": payload_size,
            "Route": event.get("path", "unknown") if isinstance(event, dict) else "unknown",
            "Environment": environment,
            "requestId": request_id
        }

        if anomaly_detected:
            emf["_aws"]["CloudWatchMetrics"][0]["Metrics"].append({"Name": "anomaly_count", "Unit": "Count"})
            emf["anomaly_count"] = 1
            emf["anomaly_details"] = {
                "vendor": parsed_body.get('vendor'),
                "type": parsed_body.get('type')
            }

        # Important: log exactly one top-level JSON object for EMF (no surrounding text)
        print(json.dumps(emf))

        # --- Explicitly publish metrics to CloudWatch --- 
        metric_namespace = "MyApp/API"
        dimensions = [
            {'Name': 'Route', 'Value': event.get("path", "unknown") if isinstance(event, dict) else "unknown"},
            {'Name': 'Environment', 'Value': environment}
        ]

        metrics_to_publish = [
            {'MetricName': 'request_count', 'Value': 1, 'Unit': 'Count'},
            {'MetricName': 'request_latency_ms', 'Value': duration_ms, 'Unit': 'Milliseconds'},
            {'MetricName': 'payload_size_bytes', 'Value': payload_size, 'Unit': 'Bytes'},
        ]

        if anomaly_detected:
            metrics_to_publish.append({'MetricName': 'anomaly_count', 'Value': 1, 'Unit': 'Count'})

        # Add dimensions to all metrics before sending
        for metric in metrics_to_publish:
            metric['Dimensions'] = dimensions

        try:
            cloudwatch.put_metric_data(
                Namespace=metric_namespace,
                MetricData=metrics_to_publish
            )
        except Exception as e:
            # Log failure to emit metric but don't fail the request
            print(f"Could not publish metrics to CloudWatch: {e}")

        # Return response with anomaly info if detected
        response_body = {"message": "Hello from Lambda!", "requestId": request_id}
        if anomaly_detected:
            response_body["anomaly"] = "detected"
            response_body["details"] = {
                "vendor": parsed_body.get('vendor'),
                "type": parsed_body.get('type')
            }

        return {
            "statusCode": 200,
            "body": json.dumps(response_body)
        }

    except Exception as e:
        # Emit an error metric
        emf_err = {
            "_aws": {
                "Timestamp": int(time.time() * 1000),
                "CloudWatchMetrics": [
                    {
                        "Namespace": "MyApp/API",
                        "Dimensions": [["Route", "Environment"]],
                        "Metrics": [{"Name": "error_count", "Unit": "Count"}]
                    }
                ]
            },
            "error_count": 1,
            "Route": event.get("path", "unknown") if isinstance(event, dict) else "unknown",
            "Environment": environment,
            "error": str(e)
        }
        print(json.dumps(emf_err))
        # Also log exception to CloudWatch logs
        print("Exception:", str(e))

        # --- Explicitly publish error metric to CloudWatch ---
        try:
            cloudwatch.put_metric_data(
                Namespace="MyApp/API",
                MetricData=[{
                    'MetricName': 'error_count',
                    'Value': 1,
                    'Unit': 'Count',
                    'Dimensions': [
                        {'Name': 'Route', 'Value': event.get("path", "unknown") if isinstance(event, dict) else "unknown"},
                        {'Name': 'Environment', 'Value': environment}
                    ]
                }]
            )
        except Exception as cw_e:
            print(f"Could not publish error metric to CloudWatch: {cw_e}")
        return {
            "statusCode": 500,
            "body": json.dumps({"message": "Internal error", "error": str(e)})
        }
