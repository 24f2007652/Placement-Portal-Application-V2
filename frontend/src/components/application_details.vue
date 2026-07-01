<template>
  <div class="container">


<h2>Applications</h2>
  <table class="table table-bordered">
    <thead>
      <tr>
        <th>Application ID</th>
        <th>Student Name</th>
        <th>Job Title</th>
        <th>Status</th>
        <th>Date</th>
      </tr>
    </thead>
    <tbody>
      <tr v-for="application in filteredApplications" :key="application.application_id">
        <td>{{ application.application_id }}</td>
        
        <td>{{ application.student_name }}</td>
        <td>{{ application.job_title }}</td>
        <td>
            <select
        class="form-control"
        v-bind="application_status"
        @click="updateStatus(application.application_id)"
      >
        <option disabled value="">Select Status</option>
        <option v-for="option in status_options" :value="option">
          {{ option }}
        </option>
      </select>
        </td>
        <td>{{ application.date }}</td>
        
      </tr>
    </tbody>
  </table>
  </div>
</template>

<script>

import axios from 'axios'
export default {

    data(){
        return{
            application_status:'',
        }
    },

    props:['applications','placement_id','status_options'],


    methods: {

        async updateStatus(application_id){
            try {
                const token = localStorage.getItem('token');
                const response = await axios.put(`http://localhost:5000/application/${application_id}`, {
                    status: this.application_status
                },
                {
                    headers: {
                        Authorization: `Bearer ${token}`
                    }
                });
                console.log('Status updated successfully:', response.data);
            } catch (error) {
                console.error('Error updating status:', error);
            }
        }


    },

    computed: {
      filteredApplications() {
        return this.applications.filter(
          (application) => {
            return String(application.placement_id) === String(this.placement_id)
          }
        )
      },
    },



}


</script>