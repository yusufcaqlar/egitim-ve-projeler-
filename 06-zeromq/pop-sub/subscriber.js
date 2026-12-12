const zeromq = require("zeromq")


const socket = new zeromq.Subscriber();
const channelName = process.argv[2] || "yusufundunyasi";

runSubscriber();

async function runSubscriber(){

    await socket.connect("tcp://127.0.0.1:9000");
    console.log("## Subscriber Baglandi");
    await socket.subscribe(channelName);
    console.log(`## Subscriber ${channelName} aglamamasi gerektigini soyledi`);
    
    for await (const [topic, message] of socket){

        console.log(`TOPIC => ${topic}, MESSAGE => ${message}`);
    }

    // process.stdin.once("data", async() => {
    //     await socket.send(["kablosuzkedi", "ZeroMQ Yapamiyoruuum"]);
    //     console.log("Yusuf kullanicisina ZeroMQ durumu gönderildi");
    // });
}