from day10_product_ops_utils import launch_gate, load_events, load_experiments, load_risks

decision = launch_gate(load_events(), load_experiments(), load_risks())
print("\nResponsible launch gate")
for check, passed in decision["checks"].items():
    status = "PASS" if passed else "REVIEW"
    print(f"{status:6} {check}")
print(f"\nLaunch decision: {'READY FOR CONTROLLED PILOT' if decision['ready'] else 'NOT READY WITHOUT FIXES'}")
