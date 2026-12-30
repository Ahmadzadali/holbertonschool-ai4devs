function displayUser(user) {
    console.log("User information:");

    console.log("Name:", user.name);
    console.log("Email:", user.email);
    console.log("Age:", user.age);
}


function main() {
    let user = null;

    displayUser(user);

    console.log("Program finished");
}


main();