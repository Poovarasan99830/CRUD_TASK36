import java.net.http.*;
import java.net.URI;

public class FlaskApiClient {
    public static void main(String[] args) throws Exception {
        HttpClient client = HttpClient.newHttpClient();

        HttpRequest request = HttpRequest.newBuilder()
            .uri(URI.create("http://127.0.0.1:5000/Products"))
            .GET()
            .build();

        HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
       
        System.out.println("Response Code: " + response.statusCode());
        System.out.println("Response Body: " + response.body());
    }
}




// C:\Program Files\Java\jdk-23\bin




// Java Program
//    ↓
// HttpClient
//    ↓
// GET /Products
//    ↓
// Flask API
//    ↓
// JSON Response
//    ↓
// Java prints output
