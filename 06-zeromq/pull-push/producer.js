const zeromq = require("zeromq");

// Soket Türü 

const sock = new zeromq.Push();

runProducer();

async function runProducer() {
    await sock.bind("tcp://127.0.0.1:9000");
    console.log("Producer veri gönderme işlemi için hazir...");
    

    process.stdin.once("data", async() => {
        for (let i = 0; i <= 10000; i++){
            await sock.send(
                "Bu bilgi producer tarafindan gonderilmiştir job (#" + i + ")"
            );
            
            await new Promise((resolve) => setTimeout(resolve, 200))
        }
    });
}