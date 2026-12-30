1. What weekly pattern will a programming article show?
i think we will see a general peak trend around the start or end of the week 
2. Will there be a yearly pattern?
i think there will be general yearly pattern maybe months which are not holidays will see more views 
3. How big do I expect the naive forecast's error to be, as a percentage?
10 - 15 % error 
4. Which kind of article will be hardest to forecast?
the articles which are rarely viewed 
5. What will break a model that was trained on 2015 to 2023 data?
maybe a disruptive move on the market which changes the dynamic of the usage of that article

observed patterns 

1. Weekly pattern: Docker, SQL and Machine learning show thick bands in the log view. That thickness is the weekday and 
weekend swing, so a 7-day seasonal baseline should do well on them.
2. Yearly pattern: Diwali has a spike every year, about ten of them, with heights from about 240,000 to 600,000. The spikes
aren't equal and don't sit on exactly the same day each year, because the festival date moves. A 365-day seasonal-naive 
forecast will miss by days and in size, and that's a failure mode to document.
3. Spikes that repeat on a schedule: Cricket World Cup shows several peaks (2015, 2019, 2023 and smaller ones in between),
which are tournaments, so a calendar feature could help.
4. A downward trend: Docker, SQL, Machine learning and Python all drift down, with a steeper fall into 2025. My guess is 
people use other tools to look things up, but that's a hypothesis, not something the data shows.
5. A short history: ChatGPT jumps up at launch in late 2022, then wanders at a high level with a few big peaks.