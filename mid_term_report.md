# Week 1

## Objective

The goal of the first week was to develop computational thinking and become comfortable with the basic ideas behind programming before writing actual code.

## Topics Covered

During this week, I explored the concepts of logic building, flowcharts, events, variables, loops and conditions. I used visual programming platforms such as Scratch and Blockly to understand how programs execute instructions and respond to user actions.

## Resources Explored

* Scratch Ideas
* Blockly Games
* CS50 Week 0
* Code.org CS Fundamentals

## Learning Summary

In this week, I studied the role of variables in storing information, loops in repeating actions, conditions in making decisions, and events in controlling program behavior and visual programming.

## Work Done

### Event-Driven Scratch Project

I explored how event-driven programs work by designing a simple camera alert system on scratch. The idea was that when a motion event occurs, the system responds by triggering an alert. 

### Camera Alert Flowchart

I created a simple flowchart representing a simple camera monitoring process.


# Week 2

## Objective

The objective of this week was to become familiar with Python as a practical programming language.

## Topics Covered

This week,I revised the fundamentals of Python programming including functions and learned how they can be used to organize code into reusable blocks. I also revised lists and dictionaries, which are commonly used data structures for storing and managing information. In addition, I studied basic testing concepts and learned how test cases can be used to verify that a program behaves as expected.

## Resources Explored

* CS50 Python
* Kaggle Python Course

## Learning Summary

Since I already had prior experience with Python, this week served as a revision of core concepts while also giving me an opportunity to strengthen my understanding through hands-on practice. I revisited functions, lists, and dictionaries and applied them by writing small programs and solving practical exercises.
Working directly with code helped reinforce how functions can be used to organize logic into reusable components and how lists and dictionaries can be used to store and manage data efficiently. I also practiced basic testing techniques to verify program behavior and improve code reliability. Overall, the week helped refresh my Python fundamentals and increased my confidence in applying these concepts to real-world programming tasks.

## Work Done

### Detection Dictionaries and Confidence Filtering

As a practical exercise, I created simple detection dictionaries representing object detection results. Each dictionary stored information such as the object label and confidence score.

I then explored confidence-based filtering, where only detections above a certain threshold are accepted. 

### Threshold Filtering Tests

I studied how testing can be used to verify program behavior. For threshold filtering, test cases can be written to check whether detections are correctly accepted or rejected based on their confidence values.

## Challenges Faced

Understanding when to use lists or dictionaries required some practice. Initially, it was also difficult to think about testing before writing code, but working through examples highlighted the importance of verifying program behavior systematically.


# Week 3

## Objective

The objective of this week was to gain a basic understanding of web development technologies and learn how modern user interfaces are structured and managed. The focus was on understanding how websites are built and how application state influences what users see on the screen.

## Topics Covered

This week focused on the fundamentals of web development, including HTML, CSS and JavaScript. I explored how HTML is used to structure web pages, CSS is used for styling and layout, and JavaScript is used to add interactivity. I also studied the basics of TypeScript and React, particularly the concept of state and how user interfaces change in response to user actions and application data.

## Resources Explored

* MDN Learn Web Development
* React Learn
* TypeScript Handbook

## Learning Summary

This week, I explored how web pages are structured using HTML and how CSS can be used to control their appearance. Through JavaScript, I learned how user interactions can be handled, allowing web pages to respond to different actions.

I also gained exposure to React and the concept of state management. One of the key ideas I learned was that user interfaces are often driven by application state, meaning that changes in data automatically result in updates to what the user sees. Although React was new to me, understanding this way of thinking helped me appreciate how complex interfaces are built and maintained.

## Work Done

### Three-Stage Dashboard Mock

As part of the lab activity, I designed a simple dashboard mockup representing three different states of an application. The dashboard was planned to transition between an idle state, a processing state and a results state. This exercise helped me understand how user interfaces can be modeled around different stages of an application's workflow.

## Challenges Faced 

Since my previous experience was primarily focused on programming and machine learning concepts, understanding frontend development and UI state management required a different way of thinking. It took some time to understand how application state influences the behavior and appearance of user interfaces.


# Week 4

## Objective

The objective of this week was to understand how different software systems communicate with each other through APIs and how data is exchanged using structured formats such as JSON. The focus was on learning the fundamentals of web requests, API design and data validation.

## Topics Covered

This week focused on understanding APIs, HTTP requests and responses, JSON data structures, status codes and validation mechanisms. I explored how client applications communicate with servers, how information is transferred between different systems and how well-defined API contracts help ensure reliable communication. I also gained exposure to FastAPI and Pydantic, which are commonly used for building and validating APIs in Python.

## Resources Explored

* FastAPI Tutorial
* Pydantic Documentation
* MDN HTTP Documentation
* Postman Learning Center

## Learning Summary

This week introduced me to the concepts that communicates between modern applications. I learned that APIs act as interfaces through which software systems exchange information. Understanding the request-response cycle helped me see how web applications, mobile applications interact with one another.

I also explored JSON as a standard format for representing structured data. In addition, I studied HTTP status codes and understood how they communicate the success or failure of requests.

Another important concept covered during the week was data validation. I learned why validating incoming data is necessary and how tools such as Pydantic can help ensure that APIs receive correctly formatted information.

## Work Done

### Designing an Image Analysis API Contract

As part of the lab activity, I designed a simple API contract for an image analysis system. The objective was to define how a client would submit an image and how the server would return the analysis results.

## Homework

### Request and Response Design

For the homework activity, I created multiple example request and response structures for different scenarios. This helped me understand how APIs should handle valid requests, invalid requests and error responses.

## Challenges Faced

Initially, understanding the interaction between clients, servers and APIs felt abstract because much of the communication happens behind the scenes. It also took some time to become comfortable reading and designing JSON structures. However, working through examples made these concepts much easier to understand.


# Week 5

## Objective

The objective of this week was to understand how complex workflows can be represented using blocks and graphs, how different processing steps are connected, how dependencies are managed and how graph validation is used.

## Topics Covered

This week focused on understanding graph-based workflows, including blocks, ports, graph validation and topological sorting. I explored how individual processing blocks can be connected to form larger pipelines. I also studied the importance of validating graph structures before execution to identify issues such as missing connections.

## Resources Explored

* React Flow Learn
* NetworkX Documentation

## Learning Summary

This week introduced me to graph-based thinking, which is widely used in workflow automation and visual programming systems. I learned that each block in a workflow performs a specific task, while ports define how data flows between different blocks. 

I also explored graph validation techniques. Another important concept I studied was topological sorting, which determines the correct order of execution for tasks that depend on one another. 

## Work Done

### Creating and Validating a Block Graph

As part of the lab activity, I designed a simple processing workflow using connected blocks. The workflow represented the sequence of operations involved in an image processing pipeline.

After creating the workflow, I manually checked whether all blocks were connected correctly and verified that there were no invalid or cyclic dependencies. 

## Challenges Faced

Initially, visualizing workflows as graphs instead of sequential programs required a different way of thinking. Understanding graph validation and topological sorting also took some time, especially when dealing with task dependencies. However, working through simple examples made these concepts much clearer.


# Week 6

## Objective

The objective of this week was to understand how digital images are represented in computers and to become familiar with basic image processing operations using OpenCV. The focus was on treating images as numerical arrays and performing fundamental transformations.

## Topics Covered

This week focused on understanding image representation, including pixels, color channels, image dimensions, resizing, grayscale conversion and cropping. I explored how images are stored as multidimensional arrays and how basic image manipulation techniques can be performed using OpenCV. 

## Resources Explored

* OpenCV Python Tutorials
* Kaggle Computer Vision

## Learning Summary

This week introduced me to practical computer vision. I learned that a digital image is essentially a collection of pixels arranged in a grid, where each pixel stores intensity or color information. Understanding images as arrays helped me connect programming concepts with image processing operations.

Using OpenCV, I explored several basic operations such as loading images, checking their dimensions, resizing them to different resolutions, converting color images to grayscale and cropping specific regions of interest.

## Work Done

### Basic Image Processing Using OpenCV

As part of the lab activity, I performed a series of basic image processing tasks using OpenCV. These included loading an image, inspecting its dimensions, resizing it to a desired resolution, converting it to grayscale and extracting a selected portion of the image through cropping.

## Challenges Faced

Initially, understanding how images are represented as multidimensional arrays was slightly challenging, especially while interpreting image dimensions and color channels. However, after experimenting with OpenCV functions and observing the outputs, these concepts became much clearer.


# Week 7

## Objective

The objective of this week was to understand the importance of image preprocessing and frame optimization in computer vision. The focus was on learning techniques that improve image quality, reduce unnecessary computations and prepare images for more accurate object detection.

## Topics Covered

This week focused on various image preprocessing techniques, including thresholding, blurring, edge detection, frame sampling and duplicate frame removal. I explored how these methods can enhance image quality, reduce noise and improve the efficiency of computer vision pipelines. I also learned why preprocessing is often an essential step before applying object detection or image analysis algorithms.

## Resources Explored

* OpenCV Image Processing Tutorials
* scikit-image Tutorials
* HackerFactor Perceptual Hash Article

## Learning Summary

This week introduced me to several preprocessing techniques that are commonly used in computer vision. I learned how thresholding can separate foreground objects from the background, while blurring helps reduce image noise and smooth unwanted details. I also explored edge detection techniques, which highlight object boundaries and make important features more visible.

Another important topic was frame efficiency. I studied how frame sampling can reduce the number of frames processed without losing significant information, making applications faster and more efficient. I also learned about duplicate frame removal using perceptual hashing, which helps eliminate nearly identical images and reduces unnecessary computation.

## Work Done

### Comparing Preprocessing Chains

As part of the lab activity, I explored different preprocessing pipelines on challenging images. I compared combinations of operations such as grayscale conversion, Gaussian blur, thresholding and edge detection to observe how each technique affected image quality and feature visibility.

## Challenges Faced 

Choosing an appropriate preprocessing pipeline for different types of images was initially challenging because each technique produces different results depending on image quality and lighting conditions. Comparing multiple preprocessing methods helped me understand the strengths and limitations of each approach.




