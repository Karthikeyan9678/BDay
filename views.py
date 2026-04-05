from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse

def proposal(request):
    return HttpResponse("""
    <html>
    <head>
        <title>For You ❤️</title>
        <style>
            body {
                background: linear-gradient(to right, #ff9a9e, #fad0c4);
                height: 100vh;
                margin: 0;
                overflow: hidden;
                display: flex;
                justify-content: center;
                align-items: center;
                font-family: 'Segoe UI', sans-serif;
            }

            .box {
                background: white;
                padding: 40px;
                border-radius: 20px;
                text-align: center;
                box-shadow: 0 10px 25px rgba(0,0,0,0.2);
                position: relative;
                z-index: 2;
            }

            h1 {
                color: #ff4d6d;
            }

            button {
                padding: 10px 20px;
                margin: 10px;
                border: none;
                border-radius: 10px;
                font-size: 16px;
                cursor: pointer;
            }

            .yes {
                background-color: #ff4d6d;
                color: white;
            }

            .no {
                background-color: #ccc;
                position: absolute;
            }

            /* ❤️ Hearts */
            .heart {
                position: absolute;
                bottom: -50px;
                font-size: 20px;
                animation: floatUp 5s linear infinite;
                opacity: 0.7;
            }

            @keyframes floatUp {
                0% {
                    transform: translateY(0) scale(1);
                    opacity: 1;
                }
                100% {
                    transform: translateY(-100vh) scale(1.5);
                    opacity: 0;
                }
            }
        </style>
    </head>

    <body>

        <div class="box">
            <h1>Will you be with me forever? ❤️</h1>
            <button class="yes" onclick="alert('I knew it 😍❤️')">Yes 💖</button>
            <button class="no" id="noBtn">No 😢</button>
        </div>

        <script>
            // No button running 😄
            const noBtn = document.getElementById("noBtn");
            noBtn.addEventListener("mouseover", function() {
                const x = Math.random() * 300;
                const y = Math.random() * 200;
                noBtn.style.left = x + "px";
                noBtn.style.top = y + "px";
            });

            // ❤️ Create floating hearts
            function createHeart() {
                const heart = document.createElement("div");
                heart.classList.add("heart");
                heart.innerHTML = "❤️";

                heart.style.left = Math.random() * 100 + "vw";
                heart.style.fontSize = (Math.random() * 20 + 10) + "px";
                heart.style.animationDuration = (Math.random() * 3 + 3) + "s";

                document.body.appendChild(heart);

                setTimeout(() => {
                    heart.remove();
                }, 5000);
            }

            setInterval(createHeart, 300);
        </script>

    </body>
    </html>
    """)
