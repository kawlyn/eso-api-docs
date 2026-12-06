+++
title = "Release"
api_version = "101051"
category = "General"
+++

# Release

Releases a button or control state, often called when the mouse is released or the control is hidden.

## Signature

```lua
Release()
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
if self.releaseOnHidden then
    self:Release()
end
