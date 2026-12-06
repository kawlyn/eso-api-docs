+++
title = "GetNumScriptedEventInvites"
api_version = "101051"
category = "General"
+++

# GetNumScriptedEventInvites

Returns the number of scripted event invites currently available.

## Signature

```lua
GetNumScriptedEventInvites()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| eventCount | integer | The number of scripted event invites currently available. |

## Example

```lua
local scriptedEventInviteCount = GetNumScriptedEventInvites()
for i = 1, scriptedEventInviteCount do
    local eventId = GetScriptedEventInviteIdFromIndex(i)
end
