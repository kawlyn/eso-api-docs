+++
title = "IsChoosingIMECandidate"
api_version = "101051"
category = "General"
+++

# IsChoosingIMECandidate

Checks whether the user is currently selecting an IME candidate.

## Signature

```lua
IsChoosingIMECandidate()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isChoosingCandidate | bool | Returns true if the user is currently selecting an IME candidate, false otherwise. |

## Example

```lua
local inCandidateWindow = windowManager:IsChoosingIMECandidate()
if inCandidateWindow then
    -- Logic for when choosing a candidate
end
