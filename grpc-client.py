import grpc
import sys
from time import perf_counter

import lab6_pb2
import lab6_pb2_grpc

if len(sys.argv) != 4:
    print("\nUsage: python grpc-client.py <server address> <endpoint> <iterations>")
    exit()

addr = sys.argv[1] + ':50051'
endpoint = sys.argv[2]
num_iterations = int(sys.argv[3])

with open('Flatirons_Winter_Sunrise_edit_2.jpg', 'rb') as img_file:
    img = img_file.read()

channel = grpc.insecure_channel(addr)

if endpoint == 'add':
    stub = lab6_pb2_grpc.AddServiceStub(channel)
    count = 1
    start = perf_counter()

    while count <= num_iterations:
        number = lab6_pb2.AddMsg(a=2, b=3)
        response = stub.Add(number)
        count += 1

    total_time = perf_counter() - start
    print(f'Time per query: {total_time / num_iterations * 1000:.2f} ms')

elif endpoint == 'rawImage':
    stub = lab6_pb2_grpc.RawImageServiceStub(channel)
    count = 1
    start = perf_counter()

    while count <= num_iterations:
        image_msg = lab6_pb2.RawImageMsg(img=img)
        response = stub.RawImage(image_msg)
        count += 1

    total_time = perf_counter() - start
    print(f'Time per query: {total_time / num_iterations * 1000:.2f} ms')

elif endpoint == 'dotProduct':
    stub = lab6_pb2_grpc.DotProductServiceStub(channel)
    count = 1
    start = perf_counter()

    a = [1.0, 2.0, 3.0]
    b = [4.0, 5.0, 6.0]

    while count <= num_iterations:
        dot_product_msg = lab6_pb2.DotProductMsg(a=a, b=b)
        response = stub.DotProduct(dot_product_msg)
        count += 1

    total_time = perf_counter() - start
    print(f'Time per query: {total_time / num_iterations * 1000:.2f} ms')

elif endpoint == 'jsonImage':
    stub = lab6_pb2_grpc.JsonImageServiceStub(channel)
    count = 1
    start = perf_counter()

    while count <= num_iterations:
        json_image_msg = lab6_pb2.JsonImageMsg(img=img)
        try:
            response = stub.JsonImage(json_image_msg)
            # print(f'Width: {response.width}, Height: {response.height}')
        except grpc.RpcError as e:
            print(f'RPC failed with status code: {e.code()}, message: {e.details()}')
        count += 1

    total_time = perf_counter() - start
    print(f'Time per query: {total_time / num_iterations * 1000:.2f} ms')
