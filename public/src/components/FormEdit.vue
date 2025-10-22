<template>
    <button @click="showForm = !showForm">Редактировать</button>
    <div v-if="showForm">
      <form>
        <input type="text" v-model="title">
        <input type="text" v-model="image">
        <input type='text' v-model="desc">
        <input type="text" v-model="price">
        <button type="button" @click="sendData()">Обновить</button>
      </form>
    </div>
</template>

<script>
import axios from 'axios'
export default {
    props: ['el'],
    data() {
        return {
            showForm: false,
            title: '',
            image: '',
            desc: '',
            price: ''
        }
    },
    mounted() {
        this.title=this.el.title
        this.image=this.el.image
        this.desc=this.el.desc
        this.price=this.el.price
    },
    methods: {
            sendData() {
                    const data = {
                        'title': this.title,
                        'image': this.image,
                        'desc': this.desc,
                        'price': this.price,
                    }

                    const url = 'http://127.0.0.1:8000/api/edit-item/' + this.el.slug

                    axios.put(url, data)
                        .then(window.location.reload())
                }
            }
}
</script>

<style scoped>
form input {
    width: 90%;
    padding: 10px 15px;
    border: 1.5px solid gray;
    border-radius: 5px;
    background: white;
    margin-bottom: 20px;
    display: block;
    color: black;
    outline: none;
    font-size: 15px;
}

button {
    width: 100%;
    padding: 10px 15px;
    background: #216E5B;
    color: white;
    margin: 20px 0;
    border: 0;
    transition: transform 500ms ease;
    cursor: pointer;
}

button:hover {
    transform: scale(1.05);
}
</style>