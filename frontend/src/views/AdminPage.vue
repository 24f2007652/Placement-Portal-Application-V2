<template>
  <h1>Admin Dashboard</h1>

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
  },
  mounted() {
    this.checkUser()
    this.getdetails()
  },
}
</script>
