+++
title = "GetIMECandidate"
api_version = "101051"
category = "General"
+++

# GetIMECandidate

Retrieves a specific candidate string from the Input Method Editor (IME) list based on the provided index.

## Signature

```lua
GetIMECandidate(luaindex index)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| index | luaindex | The index of the candidate to retrieve. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| candidate | string | The candidate string at the specified index. |

## Example

```lua
local candidate = windowManager:GetIMECandidate(i)

if candidate == " " then
    -- Handle space candidate
end
