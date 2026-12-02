// Original TOEIC-style survey and opinion questions; no reproduced official prompts.
const surveys=`Weekend activities|What do you usually do on weekends?|Do you prefer spending weekends at home or going out? Why?|What are some advantages of making plans for your weekends in advance?
Public transportation|How often do you use public transportation?|What type of public transportation do you use most often? Why?|What improvements would encourage more people in your area to use public transportation?
Cooking|How often do you cook at home?|Do you prefer cooking alone or with other people? Why?|What are the benefits of learning how to cook at a young age?
Online shopping|When was the last time you bought something online?|What is most important to you when choosing an online store?|What are some disadvantages of shopping online instead of visiting a store?
Reading|Where do you usually read books or articles?|Do you prefer printed books or electronic books? Why?|How can libraries encourage more young people to read?
Exercise|What kind of exercise do you usually do?|Would you rather exercise alone or with a friend? Why?|What should people consider when choosing a fitness center?
Travel|When did you last take a trip?|Do you prefer traveling to cities or to the countryside? Why?|What is the most important thing to prepare before taking a trip?
Restaurants|How often do you eat at restaurants?|What do you consider when selecting a restaurant?|Would you recommend using online restaurant reviews when choosing a place to eat? Why?
Learning languages|Where do you usually study a foreign language?|Do you prefer learning with a teacher or studying independently? Why?|What are some effective ways to practice speaking a foreign language?
Movies|How often do you watch movies?|Do you prefer watching movies at home or at a theater? Why?|What factors influence your decision to watch a particular movie?
Mobile phones|How long have you used your current mobile phone?|Which feature of your phone do you use the most? Why?|What are the advantages of limiting mobile phone use during meals?
Clothing|Where do you usually buy clothes?|Do you prefer buying clothes online or in person? Why?|What factors should people consider when buying clothes for work?
Music|When do you usually listen to music?|Do you prefer listening to recorded music or attending live performances? Why?|What are the benefits of learning to play a musical instrument?
Community events|When was the last time you attended a community event?|Which type of community event interests you most? Why?|What can organizers do to encourage more residents to attend local events?
Workspaces|Where do you usually study or work?|Do you prefer working in a quiet place or a place with other people? Why?|What facilities are important in a good study or work environment?
Gifts|When was the last time you bought a gift?|Do you prefer giving practical gifts or decorative gifts? Why?|What should someone consider when choosing a gift for a coworker?
Photography|How often do you take photographs?|Do you prefer using a camera or a smartphone to take pictures? Why?|Why might people want to keep printed photographs instead of only digital ones?
Online classes|Have you ever taken an online class?|Do you prefer recorded lessons or live online lessons? Why?|What can teachers do to make online classes more engaging?
Parks|How often do you visit parks?|What activities do you enjoy doing in a park?|What facilities should a city provide in public parks?
Workplace training|Have you ever participated in a training program?|Would you prefer a short workshop or a series of classes? Why?|What makes a workplace training program useful for new employees?
News|Where do you usually get the news?|Do you prefer reading news articles or watching news videos? Why?|What should people consider when choosing a reliable source of news?
Volunteering|When was the last time you helped at a community event?|What kind of volunteer work would you be interested in doing?|What are the benefits of volunteering for university students?
Transportation to work|How long does it take you to get to school or work?|Do you prefer walking or taking public transportation for short journeys? Why?|What are some advantages of living close to your workplace or school?
Home organization|How often do you clean your room or home?|Do you prefer organizing your belongings yourself or getting help? Why?|What are some ways to keep a small living space organized?
Museums|How often do you visit museums?|Do you prefer visiting museums alone or with a group? Why?|How could museums make their exhibitions more interesting to visitors?
Team activities|How often do you work on tasks with other people?|Do you prefer being a team leader or a team member? Why?|What qualities are important when selecting people for a team project?
Weather|What kind of weather do you enjoy most?|How do you usually check the weather forecast?|How does the weather influence the activities people choose during their free time?
Food delivery|How often do you order food for delivery?|What is most important when choosing a food delivery service?|What are the advantages and disadvantages of having food delivered?
Study habits|When do you usually study?|Do you prefer studying in the morning or in the evening? Why?|What habits can help students concentrate better while studying?
Vacations|How often do you take a vacation?|Would you rather spend a vacation in one place or visit several places? Why?|What are the benefits of taking a short vacation close to home?`;
export const surveysBank=surveys.split('\n').map((line,i)=>{const [topic,...questions]=line.split('|');return{id:`survey-${i+1}`,topic,questions}});
const opinions=`Do you agree or disagree that employees should be allowed to choose their own working hours?
Would you prefer to work for a small company or a large company? Why?
Which is more important for a new employee: technical knowledge or communication skills?
Do you agree or disagree that companies should provide free training for their employees?
What is the most important quality of a successful team leader?
Would you prefer to learn a new skill by taking a class or by practicing independently?
Do you agree or disagree that students should be required to participate in group projects?
Which is more beneficial for university students: a part-time job or a volunteer activity?
Should schools teach practical skills such as cooking and managing money?
Do you agree or disagree that homework should be replaced by more in-class activities?
Which is a better way to spend free time: playing sports or reading books?
Would you prefer to live close to your workplace or in a quieter area farther away?
Do you agree or disagree that cities should provide more public bicycle facilities?
What is the most important factor when choosing a place to live?
Would you rather travel alone or with friends? Why?
Do you agree or disagree that businesses should offer discounts to regular customers?
Which is more important when purchasing a product: quality or price?
Do you think people should repair old items instead of buying new ones?
Would you prefer to shop at small local stores or large shopping centers?
Do you agree or disagree that people should spend less time on social media?
Which is a better way to communicate with coworkers: email or face-to-face conversation?
Should people turn off their mobile phones during meetings?
Do you agree or disagree that museums should offer free admission to students?
What is the most important benefit of attending live cultural events?
Would you prefer to spend your vacation at a resort or explore a new city?
Do you agree or disagree that exercising regularly is easier with other people?
Which is more important for a healthy lifestyle: getting enough sleep or exercising?
Should employers provide facilities where workers can exercise?
Do you agree or disagree that restaurants should provide information about the nutritional value of meals?
What is the most effective way to reduce waste in a community?
Do you think public transportation should be less expensive to encourage people to use it?
Which is more useful for improving a neighborhood: more parks or more public libraries?
Should cities organize more free community events?
Do you agree or disagree that people should learn a foreign language before traveling abroad?
Would you prefer to attend a conference online or in person?
Which is more important in choosing a university: the quality of its courses or its location?
Do you agree or disagree that students should be allowed to choose all their own courses?
Is it better to focus on one skill or to learn several different skills?
What is the most important reason for having hobbies?
Do you agree or disagree that employers should encourage employees to take regular breaks?
Would you rather receive advice from an experienced coworker or find information on your own?
Should companies ask employees for feedback before changing workplace policies?
Do you agree or disagree that team members should rotate leadership responsibilities?
Which is more important for a successful presentation: clear visual materials or confident delivery?
Would you prefer to attend a morning class or an evening class?
Do you think students learn more from field trips than from classroom lessons?
Should libraries offer more digital resources or more printed books?
Do you agree or disagree that children should spend more time playing outdoors?
Which is more useful when choosing a restaurant: personal recommendations or online reviews?
Would you prefer to give someone an experience or a physical gift?
Do you agree or disagree that people should prepare meals at home more often?
Should stores provide longer return periods for products purchased online?
Which is better for learning about a new place: taking a guided tour or exploring independently?
Do you agree or disagree that public buildings should have more spaces for people to relax?
Would you prefer to make detailed plans for a trip or decide what to do after arriving?
What is the most important factor when choosing an exercise program?
Do you agree or disagree that people should learn how to use basic computer programs at school?
Which is more effective for motivating students: individual feedback or group rewards?
Do you think people should spend more time helping their local communities?
Would you prefer a job that offers a high salary or a job that offers more free time?`;
export const opinionsBank=opinions.split('\n').map((prompt,i)=>({id:`opinion-${i+1}`,prompt}));
