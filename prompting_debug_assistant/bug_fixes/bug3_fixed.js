function displayUser(user) {
    console.log("User information:");
    console.log("Name:", user.name);
    console.log("Email:", user.email);
    console.log("Age:", user.age);
}

function main() {
    let user = {
        name: "Ali",
        email: "ali@example.com",
        age: 20
    };

    displayUser(user);

    console.log("Program finished");
}

main();