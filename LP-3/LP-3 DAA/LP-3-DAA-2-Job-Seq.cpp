// JOB SEQUENCING USING GREADY

#include<bits/stdc++.h>
using namespace std; 

struct Job 
{ 
    int id; 
    int deadline; 
    int profit; 
}; 

class JobScheduler 
{
    public:
    
    bool static compareByProfit(Job a, Job b){
        return (a.profit > b.profit);
    }

    vector<int> scheduleJobs(Job jobs[], int jobCount) 
    { 
        sort(jobs, jobs + jobCount, compareByProfit);
        
        int maxDeadline = 0;
        for(int i = 0; i < jobCount; i++){
            maxDeadline = max(maxDeadline, jobs[i].deadline);
        }
        
        vector<int> timeSlots(maxDeadline + 1, -1);
        
        int jobsScheduledCount = 0;
        int totalProfit = 0;
        
        for(int i = 0; i < jobCount; i++){
            for(int j = jobs[i].deadline; j > 0; j--){
                if(timeSlots[j] == -1){
                    timeSlots[j] = jobs[i].id;
                    jobsScheduledCount++;
                    totalProfit += jobs[i].profit;
                    break;
                }
            }
        }
        return {jobsScheduledCount, totalProfit};
    } 
};


int main() 
{ 
    int jobCount = 5;
    Job jobs[] = {
        {1, 2, 100},
        {2, 1, 19},
        {3, 2, 27},
        {4, 1, 25},
        {5, 1, 15}
    };
    
    JobScheduler scheduler;
    vector<int> result = scheduler.scheduleJobs(jobs, jobCount);
    
    cout << "Jobs scheduled: " << result[0] << endl;
    cout << "Total profit: " << result[1] << endl;
    
    return 0; 
}