+++
title = "GetNumIMECandidates"
api_version = "101051"
category = "General"
+++

# GetNumIMECandidates

Returns the number of Input Method Editor (IME) candidates available.

## Signature

```lua
GetNumIMECandidates()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numCandidates | integer | The number of IME candidates. |

## Example

```lua
local numCandidates = windowManager:GetNumIMECandidates()
if numCandidates > 0 then
    self.control:SetHidden(false)
end
