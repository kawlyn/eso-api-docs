+++
title = "SecurePostHook"
api_version = "101051"
category = "General"
+++

# SecurePostHook

Attaches a secure hooking function to a target table's method, executing it after the original function completes.

## Signature

```lua
SecurePostHook(*table* _targetTable_, *string* _functionName_, *function* _hookingFunction_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| targetTable | table | The table containing the function to hook. |
| functionName | string | The name of the function to hook. |
| hookingFunction | function | The function to run after the target function. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

No examples found in call sites.
