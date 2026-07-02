<template>

<div class="container ">
    <form class="form-control" @submit.prevent="updateStatus(application.application_id)">
    
        
        <h3> Student Details</h3>
        <p> Student ID : {{ application.student_id }}</p>
        <p>Student Name : {{ application.student_name }}</p>
        <p>Student Education : {{ application.student_education }}</p>
        <p>Student Branch : {{ application.student_branch }}</p>
        <p> Application Status : {{ application.status }}</p>
    

    <label class=" mb-3">Application Status</label>
        <select
        class="form-control form-select mb-3"
        v-model="application_selected_status"

        >
            <option disabled value="">Select Status</option>
            <option v-for="option in status_options" :value="option">
            {{ option }}
            </option>
        </select>
        

    <label class=" mb-3">Feedback</label>
          <input
            type="text"
            v-model="application_feedback"
            class="form-control mb-3"
            placeholder="Enter feedback" /> 

    <button type="submit" class="btn btn-primary mt-3"">Update Status</button>
    
    <div v-if="application_selected_status === 'shortlisted'">
    <label>Interview Date</label>
    <input
      type="date"
      v-model="interview_date"
      class="form-control mb-3"
    />
    
    </div>
        
    </form>
    
      
</div>

</template>




<script>
import axios from 'axios'
export default{
    data(){
        return{
            application : {},
            status_options:[],
            application_selected_status : '',
            application_feedback : '',
            interview_date: ''
        }
    },

    methods:{
        async getdetails(){
            const token = localStorage.getItem('token')
            const application_id = localStorage.getItem('application_id')

            
            const response = await axios.get(`http://localhost:5000/application/${application_id}`,{
                headers:{
                    Authorization: `Bearer ${token}`
                }
            })

            const data = response.data
            this.application = data.application
            this.application_feedback = data.application.application_feedback
            this.status_options = data.status_options
        },

        async updateStatus(application_id){
            try {
                
                const token = localStorage.getItem('token');

                if (this.interview_date === '') {
                    this.interview_date = null; 
                }
                else{
                    this.interview_date = this.interview_date.toString()
                }
                if(this.application_feedback === ''){
                    this.application_feedback = null
                }
                
                const response = await axios.put(`http://localhost:5000/application/${application_id}`, {
                    status: this.application_selected_status,
                    feedback: this.application_feedback,
                    interview_date: this.interview_date
                },
                {
                    headers: {
                        Authorization: `Bearer ${token}`
                    }
                });

                this.$router.push('company')
            } catch (error) {
                console.error('Error updating status:', error);
            }
        },


    },

    mounted(){
        this.getdetails()
    }
}




</script>