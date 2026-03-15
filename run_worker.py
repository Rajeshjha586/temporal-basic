import asyncio

from temporalio.worker import Worker
from temporalio.client import Client

from activities.activities import say_hello
from workflow.worklfow import SayHello

async def main():
    client = await Client.connect("localhost:7233", namespace="default")
    worker = Worker(client, task_queue="hello-task-queue", workflows=[SayHello], activities=[say_hello])
    await worker.run()



if __name__ == "__main__":
    asyncio.run(main())