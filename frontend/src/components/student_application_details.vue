<template>

<div class="container">
    <div class="card mb-5">
        <div class="card-header">
            
            <h3>
                Application #{{  current_application.application_id }}
            </h3>
            <h4 class="text-danger" v-if="current_application.company_blacklist_status">Company Blacklisted :(</h4>
            
            <p> Job Title : {{ current_application.job_title }} </p>
            <span class="badge text-uppercase " 
            v-bind:class="{ 
                'bg-success': current_application.status === 'selected' || current_application.status === 'shortlisted', 
                'bg-warning': current_application.status === 'pending', 
                'bg-danger': current_application.status === 'rejected' 
                }">
                {{ current_application.status }}
            </span>
        </div>
        <div class="card-body">

            <p>
                 <div class="small text-muted">Company Name</div>
                <div>{{ current_application.company_name }}</div>
            </p>
            <p>
                <div class="small text-muted">Job Description</div>
                <div>{{ current_application.job_description }}</div>
            </p>
            <p>
                <div class="small text-muted">Salary</div>
                <div>{{ current_application.salary }}</div>
            </p>
            <p>
                <div class="small text-muted">Date Submitted</div>
                <div>{{ current_application.date }}</div>
            </p>
            
            <p v-if="current_application.interview_date && current_application.status === 'shortlisted'">
                <div class="small text-muted">Interview Date</div>
                <div>{{ current_application.interview_date }}</div>
            </p>
            <p>
                <div class="small text-muted">Feedback</div>
                <div>{{ current_application.feedback }}</div>
            </p>


            
        
        </div>
    </div>
    


    
</div>



</template>







<script>

export default{

    props:['current_application'],


}


</script>