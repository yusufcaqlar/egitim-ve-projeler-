const zeromq = require("zeromq")


const socket = new zeromq.Publisher();

runPublisher();

async function runPublisher(){

    await socket.bind("tcp://127.0.0.1:9000");
    console.log("## Publisher Baglandi");
    console.log("## Mesaj Formati:'kanalaAdi: Mesaj'");

    process.stdin.on("data", (data) => {
        const userMesagge = data.toString().replace("\n", "");

        if(userMesagge == "q"){
            process.exit(0);
        }

        if(userMesagge.includes(":") && userMesagge.split(":").lenght == 2){
            const channel_message = userMesagge.split(":");
            socket.send([channel_message[0], channel_message[1]]);
        }  

        else{
            console.log("Yanlis Format! \n Mesaj Formati : 'kanalAdi:Mesaj'");
        }          

        console.log("data", userMesagge);
        // return false;
        console.log("Yusuf kullanicisina ZeroMQ durumu gönderildi");
    });
}