<template>
  <div class="container">
    <h4>New Drive</h4>
    <form @submit.prevent="submitForm">

      <label>Job Title</label><br />
      <input class="form-control" type="text" v-model="job_title" placeholder="Enter job title" />
      <br />

      <label>Job Description</label><br />
      <input
        class="form-control"
        type="text"
        v-model="job_description"
        placeholder="Enter job description"
      />
      <br />

      <label>Salary</label> <br />
      <input class="form-control" type="number" v-model="salary" placeholder="Enter salary" />
      <br />

      <label>Skills Required</label><br />
      <input
        class="form-control"
        type="text"
        v-model="skills_required"
        placeholder="Enter skills required"
      />
      <br />
      <label>CGPA</label><br />
      <input
        class="form-control"
        type="number"
        v-model="cgpa"
        placeholder="Enter CGPA"
      />
      <br />
      
      <label>Year</label><br />
      <input
        class="form-control"
        type="number"
        v-model="year"
        placeholder="Enter year"
      />
      
      <br />
      <label>Branch</label><br />
      <select
        class="form-control"
        v-model="branch"
      >
        <option disabled value="">Select branch</option>
        <option v-for="option in branches" :value="option">
          {{ option }}
        </option>
      </select>
      <br />
      <br />

      <label>Joining Date</label><br />
      <input
        class="form-control"
        type="Date"
        v-model="joining_date"
        placeholder="Enter joining date"
      />
      <br />
      
      <br />
      <label>Application Deadline</label><br />
      <input
        class="form-control"
        type="Date"
        v-model="application_deadline"
        placeholder="Enter application deadline"
      />
      <br />

      <button class="btn btn-primary" type="submit">Create Placement</button>
    </form>
  </div>
</template>

<script>
import axios from 'axios';

export default {
  data() {
    return {
      job_title: '',
      job_description: '',
      salary: '',
      skills_required: '',
      cgpa: '',
      year: '',
      branch: '',
      joining_date: '',
      application_deadline: '',
    }
  },

  emits: ['placement-created'],
  props:['company_id', 'branches'],
  
  methods:{
    async submitForm(){
      const token = localStorage.getItem('token');
      try {
        await axios.post('http://localhost:5000/placement', {
          company_id: this.company_id,
          job_title: this.job_title,
          job_description: this.job_description,
          salary: this.salary,
          skills_required: this.skills_required,
          cgpa: this.cgpa,
          year: this.year,
          branch: this.branch,
          joining_date: this.joining_date,
          application_deadline: this.application_deadline
        }, {
          headers: {
            'Authorization': `Bearer ${token}`
          }
        })

        this.$emit('placement-created')
      } catch (error) {
        alert('Failed to create placement. Please try again.')
        console.error(error)
      }
    }
  }
}
</script>
