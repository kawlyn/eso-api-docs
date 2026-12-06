+++
title = "ResetVideoCancelConfirmation"
api_version = "101051"
category = "General"
+++

# ResetVideoCancelConfirmation

Resets the video cancel confirmation state.

## Signature

```lua
ResetVideoCancelConfirmation()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local function ClearConfirmationUpdate(self)
    g_confirmStarted = nil
    self:SetHandler("OnUpdate", nil)
    ResetVideoCancelConfirmation()
end
