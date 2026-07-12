<template>

<div class="container">
    <div class="card mb-5 ">
        <div class="card-header bg-secondary bg-gradient" style="--bs-bg-opacity: .3;">
            
            <h3>
                Application #{{  current_application.application_id }}
            </h3>
            <h4 class="text-danger" v-if="current_application.company_blacklist_status">Company Blacklisted :(</h4>
            
            <p> Job Title : {{ current_application.job_title }} </p>
            
            <span class="badge text-uppercase " 
            v-bind:class="{ 
                'bg-success': current_application.status === 'approved' || current_application.status === 'shortlisted', 
                'bg-warning': current_application.status === 'pending', 
                'bg-danger': current_application.status === 'rejected' 
                }">
                {{ current_application.status }}
            </span>

            
            <span :class="current_application.blacklist_status ? 'badge bg-danger' : 'badge bg-success'">
              {{ current_application.blacklist_status ? 'Cancelled' : 'Active' }}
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

            <p v-if="current_application.status === 'placed' || current_application.status === 'approved'">
                <div class="small text-muted">Offer Letter</div>
                <div class="row ">
                    <div class="col-3">

                        <button @click="viewOfferLetter(current_application.offer_letter_link) " class='btn btn-primary col-6 '>
                            View Offer Letter
                        </button>
                    </div>
                    <div class="col-2">

                        <button @click="downloadOfferLetter(current_application.offer_letter_link)" class='btn btn-secondary '>
                           Download Offer Letter
                       </button>
                    </div>
                </div>
                 <div>
                   
                </div>
            </p>




            
        
        </div>
    </div>
    


    
</div>



</template>







<script>

export default{

    props:['current_application'],

    methods:{
        viewOfferLetter(path) {
            window.open(`http://127.0.0.1:5000/${path}`, "_blank")
        },

        downloadOfferLetter(path) {
            window.open(`http://127.0.0.1:5000/download/${path}`, "_blank")
        }
        
        
    }


}


</script>