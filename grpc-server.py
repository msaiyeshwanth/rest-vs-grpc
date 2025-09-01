import grpc
from concurrent import futures
import time
import io
import socket  
from PIL import Image

import lab6_pb2
import lab6_pb2_grpc


class AddServicer(lab6_pb2_grpc.AddServiceServicer):
    def Add(self, request, context):
        response = lab6_pb2.AddReply()
        response.sum = request.a + request.b
        return response

class RawImageServicer(lab6_pb2_grpc.RawImageServiceServicer):
    def RawImage(self, request, context):
        img = Image.open(io.BytesIO(request.img))
        response = lab6_pb2.ImageReply()
        response.width = img.size[0]
        response.height = img.size[1]
        return response

class DotProductServicer(lab6_pb2_grpc.DotProductServiceServicer):
    def DotProduct(self, request, context):
        result = sum(a * b for a, b in zip(request.a, request.b))
        response = lab6_pb2.DotProductReply()
        response.dotproduct = result
        return response

class JsonImageServicer(lab6_pb2_grpc.JsonImageServiceServicer):
    def JsonImage(self, request, context):
        img_data = request.img  
        img = Image.open(io.BytesIO(img_data))
        response = lab6_pb2.ImageReply()
        response.width = img.size[0]
        response.height = img.size[1]
        return response

server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))

lab6_pb2_grpc.add_AddServiceServicer_to_server(AddServicer(), server)
lab6_pb2_grpc.add_RawImageServiceServicer_to_server(RawImageServicer(), server)
lab6_pb2_grpc.add_DotProductServiceServicer_to_server(DotProductServicer(), server)
lab6_pb2_grpc.add_JsonImageServiceServicer_to_server(JsonImageServicer(), server)

hostname = socket.gethostname()
internal_ip = socket.gethostbyname(hostname)

print(f'Starting server. Listening on internal IP {internal_ip} and port 50051.')
server.add_insecure_port(f'{internal_ip}:50051')
server.start()
server.wait_for_termination()
