+++
title = "IsUsingCustomCandidateList"
api_version = "101051"
category = "General"
+++

# IsUsingCustomCandidateList

Checks if the window manager is using a custom candidate list, typically for IME input.

## Signature

```lua
IsUsingCustomCandidateList()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isUsingCustomCandidateList | bool | None |

## Example

```lua
local windowManager = GetWindowManager()
if windowManager:IsUsingCustomCandidateList() then
    -- Logic for custom candidate list
end
