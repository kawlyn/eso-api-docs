+++
title = "CanCommunicateWith"
api_version = "101051"
category = "General"
+++

# CanCommunicateWith

Determines whether communication is permitted with a specific character or console ID, taking into account communication restrictions.

## Signature

```lua
CanCommunicateWith(string characterOrDisplayName, id64 consoleId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| characterOrDisplayName | string | The name of the character or display name to check. |
| consoleId | id64 | The console ID of the target. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isCommunicationPermitted | bool | True if communication is permitted, false otherwise. |

## Example

```lua
local target = "PlayerName"
if IsCommunicationRestricted() then
    local isRestrictedCommunicationPermitted = CanCommunicateWith(target)
    if isRestrictedCommunicationPermitted then
        ZO_GetChatSystem():StartTextEntry("Hello", CHAT_CHANNEL_SAY, target)
    end
end
