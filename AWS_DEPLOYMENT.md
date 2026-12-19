# Week 7 AWS Elastic Beanstalk Deployment Evidence

Fill out every field below after deploying `calculator-webservice` (`target/calculator-webservice-1.0.0.jar`) to **AWS Elastic Beanstalk (Corretto 21 on Amazon Linux 2023)** and terminating the environment.

- **Student Name:** Riwaz Bajracharya
- **Student ID:** Riobazz (AWS Academy user5667510)
- **AWS Region:** `us-east-1`
- **Elastic Beanstalk URL:** http://ccd-week7-calc-1797702925.eba-q23kpasy.us-east-1.elasticbeanstalk.com
- **Info Endpoint Tested (`/api/info`):** `GET http://ccd-week7-calc-1797702925.eba-q23kpasy.us-east-1.elasticbeanstalk.com/api/info` returned HTTP 200 `{"student":"Riwaz Bajracharya","service":"calculator-webservice"}`
- **Cleanup Confirmed (EB Environment Terminated):** Yes. Terminated environment `ccd-week7-calc-1797702925` and deleted application `ccd-week7-calculator` in Elastic Beanstalk.

## Reflection & Observations
1. `application.properties` sets `server.port=${PORT:5000}` because AWS Elastic Beanstalk's Corretto 21 / Java SE platform routes traffic through its reverse proxy (nginx) to port `5000` by default (or passes a `PORT` environment variable). Falling back to `5000` ensures the Spring Boot app listens on the exact port Elastic Beanstalk expects while still honoring `PORT` if overridden.
2. Both `CalculatorClient` (Java 21 `HttpClient`) and `calculator_client.py` (Python `urllib.request`) were tested against the live AWS URL `http://ccd-week7-calc-1797702925.eba-q23kpasy.us-east-1.elasticbeanstalk.com`. With inputs `12` and `4`:

   ```text
   ADD [200] -> {"a":12.0,"operation":"add","result":16.0,"b":4.0}
   SUBTRACT [200] -> {"a":12.0,"operation":"subtract","result":8.0,"b":4.0}
   MULTIPLY [200] -> {"a":12.0,"operation":"multiply","result":48.0,"b":4.0}
   DIVIDE [200] -> {"a":12.0,"operation":"divide","result":3.0,"b":4.0}
   ```

   And divide-by-zero (`12`, `0`) returned `DIVIDE [400] -> {"error":"Cannot divide by zero"}`.
3. Compared to SOAP/WSDL (Weeks 4 & 6), REST/JSON (Week 7) has much smaller, human-readable payloads without XML envelopes or WSDL schemas, and works immediately with lightweight HTTP clients (`curl`, browser `fetch`, Python `urllib`, Java `HttpClient`) without generating service stubs or `ChannelFactory` proxies.
4. During deployment, it was important to select the Java SE **`Corretto 21 running on 64bit Amazon Linux 2023`** platform stack rather than `Tomcat 11 Corretto 21`, because `calculator-webservice-1.0.0.jar` is a self-contained executable Spring Boot JAR (with embedded Tomcat) rather than a WAR archive.
5. Terminating unused Elastic Beanstalk environments shuts down the underlying EC2 instance and associated AWS resources so they do not continue consuming AWS Academy Learner Lab budget or Free Tier hours after testing.
