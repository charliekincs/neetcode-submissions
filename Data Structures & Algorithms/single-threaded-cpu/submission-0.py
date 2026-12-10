class Solution:
    def getOrder(self, tasks: List[List[int]]) -> List[int]:
        order = sorted(range(len(tasks)), key=lambda k: tasks[k][0])
        heap = []
        res = []

        time = 0
        order_pos = 0
        while len(res) < len(tasks):
            while order_pos < len(order) and (task := tasks[order[order_pos]]) and task[0] <= time:
                enqueue_time, process_time = task
                heapq.heappush(heap, (process_time, order[order_pos]))
                order_pos += 1
            
            if heap:
                cur_process_time, cur_task = heapq.heappop(heap)
                res.append(cur_task)
                time += cur_process_time
            else:
                time = tasks[order[order_pos]][0]
        
        return res
