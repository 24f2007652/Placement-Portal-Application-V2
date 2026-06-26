<template>
  <h1>Admin Dashboard</h1>

  <h4>
    Total Companies: {{ total_companies }} <br>
    Total Students: {{ total_students }} <br>
    Total Applications: {{ total_applications }}<br>
    Total Job Positions: {{ total_job_positions }}<br>
  </h4>

  <h2>Companies</h2>
  <table>
    <thead>
      <tr>
        <th>Company ID</th>
        <th>Company Name</th>
        <th>HR Contact</th>
        <th>Profile</th>
        <th>Approval Status</th>
        <th>Actions</th>
      </tr>
    </thead>
    <tbody>
      <tr v-for="company in companies" :key="company.company_id">
        <td>{{ company.company_id }}</td>
        <td>{{ company.company_name }}</td>
        <td>{{ company.hr_contact }}</td>
        <td>{{ company.profile }}</td>
        <td>{{ company.approval_status.value }}</td>
        <td>
          <select @change="toggleCompanyApproval(company, $event)" :value="company.approval_status">
            <option value="pending">Pending</option>
            <option value="approved">Approved</option>
            <option value="rejected">Rejected</option>
          </select>
        </td>
        <td>
          <button @click="toggleCompanyBlacklist(company)">
            {{ company.blacklist_status ? 'Unblacklist' : 'Blacklist' }}
          </button>
        </td>
      </tr>
    </tbody>
  </table>

  <h2>Students</h2>
  <table>
    <thead>
      <tr>
        <th>Student ID</th>
        <th>Student Name</th>
        <th>Branch</th>
        <th>Blacklist Status</th>
      </tr>
    </thead>
    <tbody>
      <tr v-for="student in students" :key="student.student_id">
        <td>{{ student.student_id }}</td>
        <td>{{ student.student_name }}</td>
        <td>{{ student.branch }}</td>
        <td> 
          <button @click="toggleStudentBlacklist(student)">
            {{ student.blacklist_status ? 'Unblacklist' : 'Blacklist' }}
          </button>
        </td>
      </tr>
    </tbody>
  </table>
</template>

<script>
import axios from 'axios'

export default {
  data() {
    return {
      companies: [],
      students: [],
      total_comapnies: 0,
      total_students: 0,
      total_applications: 0,
      total_job_positions: 0,
    }
  },
  methods: {
    checkUser() {
      const role = localStorage.getItem('role')

      if (role != 'admin') {
        alert('You are not an admin!')
        this.$router.push('/login')
      }
    },

    async getdetails() {
      const token = localStorage.getItem('token')
      const response = await axios.get('http://127.0.0.1:5000/admin', {
        headers: {
          Authorization: `Bearer ${token}`,
        },
      })

      const data = response.data
      this.companies = data.companies
      this.students = data.students
      this.total_companies = data.total_companies
      this.total_students = data.total_students
      this.total_applications = data.total_applications
      this.total_job_positions = data.total_job_positions
      
    },

    async toggleCompanyApproval(company, event) {
      try {
        const token = localStorage.getItem('token')
        const newStatus = event.target.value

        const response = await axios.put(
          `http://127.0.0.1:5000/admin/company/${company.company_id}`,
          { approval_status: newStatus },
          {
            headers: {
              Authorization: `Bearer ${token}`,
            },
          },
        )

        company.approval_status = newStatus
        alert('Status updated successfully!')
      } catch (error) {
        console.error('Error updating the approval status ', error)
        alert('Error updating the approval status')
      }
    },

    async toggleCompanyBlacklist(company){
        try{
           const token = localStorage.getItem('token')
           const newblacklistStatus = !company.blacklist_status

           const response = await axios.put(
            `http://127.0.0.1:5000/company/${company.company_id}`,
            {
              blacklist_status : newblacklistStatus
            },
            {
              headers: {
                            'Authorization': `Bearer ${token}`
                        }
            }
           );
           
           company.blacklist_status = newblacklistStatus;
           alert(`Company ${newblacklistStatus ? 'blacklisted' : 'unblacklisted'} successfully!`)
          }
          catch(error){
            console.error("Error updating blacklist status: ", error);
            alert("Error updating blacklist status!");

        }
    },

    async toggleStudentBlacklist(student){
        try{
           const token = localStorage.getItem('token')
           const newblacklistStatus = !student.blacklist_status

           const response = await axios.put(
            `http://127.0.0.1:5000/student/${student.student_id}`,
            {
              blacklist_status : newblacklistStatus
            },
            {
              headers: {
                            'Authorization': `Bearer ${token}`
                        }
            }
           );
           
           student.blacklist_status = newblacklistStatus;
           alert(`Student ${newblacklistStatus ? 'blacklisted' : 'unblacklisted'} successfully!`)
          }
          catch(error){
            console.error("Error updating blacklist status: ", error);
            alert("Error updating blacklist status!");

        }
    }
  },
  mounted() {
    this.checkUser()
    this.getdetails()
  },
}
</script>
