<script setup>
import placement_form from '@/components/placement_form.vue'
import application_details from '@/components/application_details.vue'
</script>

<template>
  <div class="container">
    <h2 class="mb-4 mt-3">Welcome {{ company_details.company_name }}!</h2>

    <h1 v-if="showPendingStatus">Approval Status Pending</h1>

    <div v-if="!company_details.blacklist_status">
      <button class="mb-3 btn btn-primary mt -2" @click="toggleForm()">New Drive</button>

      <placement_form
        v-if="showform"
        :company_id="company_id"
        :branches="branches"
        @placement-created="handlePlacementCreated"
      />

      <h2>Drives</h2>
      <table class="table table-bordered">
        <thead>
          <tr>
            <th>Placement ID</th>
            <th>Company ID</th>
            <th>Job Title</th>
            <th>Job Description</th>
            <th>Salary</th>
            <th>Status</th>
            <th>No. of Applications</th>
            <th>Actions</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="placement in placements" :key="placement.placement_id">
            <td>{{ placement.placement_id }}</td>
            <td>{{ placement.company_id }}</td>
            <td>{{ placement.job_title }}</td>
            <td>{{ placement.job_description }}</td>
            <td>{{ placement.job_salary }}</td>
            <td>
              <div class=" btn-group">
                
                   <button class="btn btn-secondary me-3 btn-sm"   @click="togglePlacementStatus(placement)">
                    {{ placement.status ? 'Active' : 'Closed' }}
                  </button>
                
                
                  <button class = "btn btn-primary btn-sm"  @click="toggleViewApplication(placement.placement_id)">View Details</button>

                  
              </div>
             
            </td>
            <td>{{ placement.applications_count }}</td>
            <td>
              <button  class = "btn btn-danger" @click="deletePlacement(placement.placement_id)">Delete</button>
            </td>
          </tr>
        </tbody>
      </table>

      <application_details
        v-if="show_application"
        :applications="applications"
        :placement_id="selectedPlacementId"
        :status_options="status_options"
      />

      <h2>Shortlisted / Approved Candidates</h2>
      <table class="table table-bordered">
        <thead>
          <tr>
            <th>Student ID</th>
            <th>Application Status</th>
            <th>Student Name</th>
            <th>Job Title</th>
            <th>Interview Date</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="application in filteredApplications" :key="application.application_id">
            <td>{{ application.student_id }}</td>
            <td>{{ application.status }}</td>
            <td>{{ application.student_name }}</td>
            <td>{{ application.job_title }}</td>
            <td>{{ application.interview_date }}</td>
          </tr>
        </tbody>
      </table>
    </div>
    <div v-if="company_details.blacklist_status">
      <p class="alert alert-danger">Your company is blacklisted.</p>
    </div>
  </div>
</template>

<script>
import axios from 'axios'

export default {
  data() {
    return {
      approval_status: localStorage.getItem('approval_status'),
      company_id: '',
      branches: [],
      placements: [],
      applications: [],
      showform: false,
      show_application: false,
      selectedPlacementId: '',
      company_details: {},
      applications_count: 0,
    }
  },
  methods: {
    checkUser() {
      const role = localStorage.getItem('role')
      if (role != 'company') {
        alert('You are not company!')
        this.$router.push('/login')
      }
    },

    async getdetails() {
      const token = localStorage.getItem('token')
      try{
      const response = await axios.get('http://127.0.0.1:5000/company', {
        headers: {
          Authorization: `Bearer ${token}`,
        },
          })

    

    
      const data = response.data
      localStorage.setItem('approval_status', data.approval_status)
      this.approval_status = data.approval_status
      this.company_id = data.company_id
      this.branches = data.branches
      this.status_options = data.status_options
      this.placements = data.placements
      this.applications = data.applications
      this.company_details = data.company_details
      this.applications_count = data.applications_count

      if (this.approval_status === 'pending' || this.approval_status === 'rejected') {
        alert('Your approval is still pending. Please wait for the admin to approve your account.')
      }
    }

      catch (error) {
      if (error.response && error.response.status === 401) {
        alert('Session expired. Please log in again.')
        this.$router.push('/login')
      } else {
        alert('Error fetching company details. Please try again later.')
        console.error('Error fetching company details: ', error)
      }
    }
    },

    toggleForm() {
      this.showform = !this.showform
    },

    toggleViewApplication(placement_id) {
      this.selectedPlacementId = placement_id
      this.show_application = !this.show_application
    },

    async handlePlacementCreated() {
      this.showform = false
      await this.getdetails()
    },

    async togglePlacementStatus(placement) {
      try {
        const token = localStorage.getItem('token')
        const newStatus = !placement.status

        const response = await axios.put(
          `http://127.0.0.1:5000/placement/${placement.placement_id}`,
          {
            status: newStatus,
          },
          {
            headers: {
              Authorization: `Bearer ${token}`,
            },
          },
        )

        placement.status = newStatus
        alert(`Placement ${newStatus ? 'activated' : 'closed'} successfully!`)
      } catch (error) {
        console.error('Error updating placement status: ', error)
        alert('Error updating placement status!')
      }
    },

    async deletePlacement(placement_id) {
      try {
        const token = localStorage.getItem('token')
        const response = await axios.delete(`http://127.0.0.1:5000/placement/${placement_id}`, {
          headers: {
            Authorization: `Bearer ${token}`,
          },
        })
        alert('Placement deleted successfully!')
        this.getdetails()
      } catch (error) {
        console.error('Error deleting placement: ', error)
        alert('Error deleting placement!')
      }
    },
  },

  computed: {
    showPendingStatus() {
      return this.approval_status === 'pending' || this.approval_status === 'rejected'
    },

    filteredApplications() {
      return this.applications.filter((application) => {
        return application.status == 'shortlisted' || application.status == 'approved' || application.status == 'placed'
      })
    },
  },

  mounted() {
    this.checkUser()
    this.getdetails()
  },

  components: {
    placement_form,
  },
}
</script>
