/**
 * Startup Connect Rwanda - Initial Mock Ecosystem Data
 * Seed data for founders, mentors, investors, startups, and connections.
 */

const RWANDAN_REGIONS = [
  "Kigali",
  "Northern Province",
  "Southern Province",
  "Western Province",
  "Eastern Province"
];

const RWANDAN_SECTORS = [
  "AgriTech",
  "FinTech",
  "GreenTech / CleanEnergy",
  "HealthTech",
  "EdTech",
  "Mobility"
];

const INITIAL_ECOSYSTEM_DATA = {
  regions: RWANDAN_REGIONS,
  sectors: RWANDAN_SECTORS,

  startups: [
    {
      id: "startup-1",
      name: "Kigali Fresh Logistics",
      founderId: "founder-1",
      founderName: "Jean-Luc Mugisha",
      sector: "AgriTech",
      stage: "Seed",
      region: "Northern Province",
      location: "Musanze / Kigali",
      logo: "KF",
      tagline: "Solar-powered cold chain logistics connecting 1,200+ rural farmers to urban grocers.",
      description: "Kigali Fresh solves post-harvest losses in Rwanda's horticulture belt by deploying IoT-enabled cold storage hubs and mobile temperature-controlled delivery. We have reduced post-harvest spoilage by 38% for Musanze cooperative farmers.",
      capitalSeeking: 150000,
      capitalRaised: 45000,
      monthlyRevenue: 18500,
      youthJobsCreated: 42,
      teamSize: 14,
      pitchDeckUrl: "#",
      website: "https://kigalifresh.rw",
      tags: ["AgriTech", "ColdChain", "IoT", "YouthJobs"],
      rating: 4.9,
      isFeatured: true
    },
    {
      id: "startup-2",
      name: "IremboPay Solutions",
      founderId: "founder-2",
      founderName: "Keza Diane Uwase",
      sector: "FinTech",
      stage: "Seed",
      region: "Kigali",
      location: "Kigali (Kacyiru)",
      logo: "IP",
      tagline: "Interoperable QR and USSD payment orchestration for informal micro-merchants.",
      description: "Over 80% of informal traders in Rwanda still handle cash due to transaction fees and interoperability hurdles. IremboPay provides unified digital ledgering and multi-wallet acceptance with sub-1% fees.",
      capitalSeeking: 300000,
      capitalRaised: 120000,
      monthlyRevenue: 34000,
      youthJobsCreated: 26,
      teamSize: 11,
      pitchDeckUrl: "#",
      website: "https://irembopay.rw",
      tags: ["FinTech", "FinancialInclusion", "Payments", "MicroMerchants"],
      rating: 4.8,
      isFeatured: true
    },
    {
      id: "startup-3",
      name: "Nyungwe EcoPower",
      founderId: "founder-3",
      founderName: "Fabrice Hakizimana",
      sector: "GreenTech / CleanEnergy",
      stage: "Series A",
      region: "Western Province",
      location: "Western Province (Rusizi)",
      logo: "NE",
      tagline: "Decentralized mini-grids and clean biomass power for coffee washing stations.",
      description: "Powering rural agricultural processing through modular hydro-solar hybrid grids. Replaced diesel generators across 24 washing stations, slashing emissions and energy costs by 45%.",
      capitalSeeking: 650000,
      capitalRaised: 350000,
      monthlyRevenue: 52000,
      youthJobsCreated: 68,
      teamSize: 22,
      pitchDeckUrl: "#",
      website: "https://nyungwe-ecopower.rw",
      tags: ["GreenTech", "Renewables", "MiniGrids", "CarbonOffset"],
      rating: 5.0,
      isFeatured: true
    },
    {
      id: "startup-4",
      name: "Akagera Drones & AI",
      founderId: "founder-4",
      founderName: "Sonia Mukamana",
      sector: "HealthTech",
      stage: "Seed",
      region: "Eastern Province",
      location: "Kayonza & Kigali",
      logo: "AD",
      tagline: "Autonomous drone delivery for emergency vaccine and blood distribution.",
      description: "Combining autonomous lightweight UAVs with predictive inventory AI to ensure zero stockouts of critical snake antivenom, vaccines, and surgical supplies across 45 remote clinics.",
      capitalSeeking: 250000,
      capitalRaised: 90000,
      monthlyRevenue: 14200,
      youthJobsCreated: 19,
      teamSize: 8,
      pitchDeckUrl: "#",
      website: "https://akageradrones.rw",
      tags: ["HealthTech", "AI", "Drones", "EmergencyLogistics"],
      rating: 4.7,
      isFeatured: false
    },
    {
