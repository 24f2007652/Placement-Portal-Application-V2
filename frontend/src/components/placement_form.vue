<template>
  <div class="container">
    <h4>New Drive</h4>
    <form>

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
      <input class="form-control" type="text" v-model="salary" placeholder="Enter salary" />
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
        type="text"
        v-model="cgpa"
        placeholder="Enter CGPA"
      />
      <br />
      
      <label>Year</label><br />
      <input
        class="form-control"
        type="text"
        v-model="year"
        placeholder="Enter year"
      />
      
      <br />
      <label>Branch</label><br />
      <input
        class="form-control"
        type="text"
        v-model="branch"
        placeholder="Enter branch"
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
      
      <br />
    </form>
  </div>
</template>

<script>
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
      application_deadline: '',
    }
  },
}
</script>
