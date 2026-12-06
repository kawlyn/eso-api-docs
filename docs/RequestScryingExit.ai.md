+++
title = "RequestScryingExit"
api_version = "101051"
category = "General"
+++

# RequestScryingExit

Requests to exit the scrying interaction when the scene is being hidden.

## Signature

```lua
RequestScryingExit()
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
if IsScryingInProgress() then
    RequestScryingExit()
end
