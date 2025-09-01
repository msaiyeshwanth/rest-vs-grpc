
| Method          | Local  | Same-Zone | Different Region |
|-----------------|--------|-----------|-------------------|
| REST add        | 2.78   | 2.96      | 296.89            |
| gRPC add        | 0.62   | 0.80      | 145.82            |
| REST rawimg     | 7.14   | 7.86      | 1196.28           |
| gRPC rawimg     | 8.35   | 8.20      | 198.99            |
| REST dotproduct  | 3.72   | 3.98      | 297.76            |
| gRPC dotproduct  | 0.67   | 0.81      | 145.67            |
| REST jsonimg    | 41.51  | 42.12     | 1342.32           |
| gRPC jsonimg    | 7.72   | 8.43      | 196.99            |
| PING            | 0.037  | 0.242     | 141               |



## 1. REST vs. gRPC for add method - small payload:

Local: gRPC is 4-5 times faster.

Same-Zone: gRPC is 3-4 times faster.

Different Region: gRPC is 2 times faster.

gRPC outperforms REST in the add method in all the tests, due to its efficient use of a persistent connection, whereas REST creates a new connection for each query.

## 2. REST vs. gRPC for rawImage method - large payload:

Local: REST is slightly faster.

Same-Zone: REST is slightly faster.

Different Region: gRPC is 6 times faster.

For the rawImage method, REST is slightly faster in local and same-zone tests due to its efficient handling of large payloads. However, for cross-region transfers, gRPC's performance is significantly better due to its ability to reuse the TCP connection, avoiding the high overhead of REST.

## 3. REST vs. gRPC for dotProduct method:

Local: gRPC is 5-6 times faster.

Same-Zone: gRPC is 4-5 times faster.

Different Region: gRPC is 2 times faster.

For the dotProduct method, gRPC shows a significant improvement over REST. gRPC's lower overhead from keeping a persistent connection and its efficient serialization allow for faster computation, even in cross-region scenarios.

## 4. REST vs. gRPC for jsonImage method - larger Payload:

Local: REST takes 41.51 ms, while gRPC takes 7.72 ms. gRPC is 5.4 times faster.

Same-Zone: REST takes 42.12 ms, while gRPC takes 8.43 ms. gRPC is 5 times faster.

Different Region: REST takes 1342.32 ms, while gRPC takes 196.99 ms. gRPC is 6.8 times faster.

The jsonImage method involves handling JSON-encoded image data. It shows the largest performance difference. REST's repeated connections and the extra overhead of handling JSON significantly slow it down, while gRPC benefits from its compact binary data format and persistent connection.

## 5. PING Latency (Baseline Network Latency)
Local: 0.037 ms - minimal latency for communication on the same machine.
Same-Zone: 0.242 - very low latency for machines in the same geographic zone.
Different Region: 141 ms - typical latency for cross-region communication.



gRPC's use of persistent TCP connections and efficient binary serialization greatly reduces overhead compared to REST, especially as network latency increases. By maintaining a single connection for multiple requests and using a compact binary format, gRPC minimizes connection setup time and reduces data transfer size. In contrast, REST creates a new TCP connection and relies on more verbose text-based formats like JSON for each request, making it less efficient in high-latency or long-distance scenarios.

gRPC leverages Protocol Buffers (Protobuf) for binary serialization, which further enhances performance by shrinking message sizes and speeding up data encoding and decoding, offering significant advantages over REST's larger, slower text-based serialization formats.
