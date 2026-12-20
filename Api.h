#ifndef API_H
#define API_H

#include <Arduino.h>

/// @brief handle the commmand give as argument
/// If the command is valid -> execute + print okReponse
/// If the command is unvalid -> print failRespponse
/// valid commands:
///    - /setpompe
///      /stepper
///      /info
/// @param command 
void handleCommand(const String& command);

void okResponse();
void failResponse();

#endif // API_H
