<template>
  <div class="container">


<h3> Received Applications</h3>
<h4>Job title : {{ applications[0].job_title }}</h4>
  <table class="table table-bordered">
    <thead>
      <tr>
        <th>Application ID</th>
        <th>Student Name</th>
        <th>Job Title</th>
        <th>Cancellation Status</th>
        <th>Actions</th>
      </tr>
    </thead>
    <tbody>
      <tr v-for="application in filteredApplications" :key="application.application_id">
        <td>{{ application.application_id }}</td>
        
        <td>{{ application.student_name }}</td>
        <td>{{ application.job_title }}</td>
        <td class="text-center">
            <span :class="application.blacklist_status ? 'badge bg-danger' : 'badge bg-success'">
              {{ application.blacklist_status ? 'Cancelled' : 'Active' }}
            </span>
          </td>
        <td>
          <button :class="application.blacklist_status ? 'btn btn-danger disabled' : 'btn btn-primary' " @click="student_application(application.application_id)">Review Application</button>
        </td>
        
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
            selectedStatuses: {},
        }
    },

    props:['applications','placement_id','status_options'],


    methods: {


        student_application(current_application_id){
            const application_id = localStorage.setItem('application_id', current_application_id);
            this.$router.push('student_application');

        },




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