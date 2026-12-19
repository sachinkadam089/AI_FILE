from litellm import completion 
 
response = completion(
    model = "gemini/gemini-3.8-flash",
    messages =[{
        "role" : "user",
        "content" : "Will i get second time married? "
    }],
    max_token = 200,
    temperature = 0.5,
    reasoning_effort = "none"
) 
print(response.choices[0].message.content)


 
response = completion(
    model = "gemini/gemini-3.8-flash",
    messages =[{
        "role" : "user",
        "content" : "Will i get second time married? "
    }],
    max_token = 200,
    temperature = 0.5,
    reasoning_effort = "medium"
) 
message =  response.choices[0].message
if hasattr(message, "reasoning_content") and message.reasoning_content:
    print("============ Models thinling content") 
    print(message.reasoning_content)

    print("===============")  
print(response.choices[0].message.content)



response = completion(
    model = "gemini/gemini-3.8-flash",
    api_key = "",
    messages =[{
        "role" : "user",
        "content" : "Will i get second time married? "
    }],
    #max_token = 200,
    #temperature = 0.5,
    #reasoning_effort = "medium"
    stream = True
) 
for chunk in response:
    delta_content = chunk.choices[0].delta.content
    if delta_content:
        print(delta_content,end="",flush=True)

#print(response.choices[0].message.content)

