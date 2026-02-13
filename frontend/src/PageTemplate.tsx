//Template for how a page should be structured
const ProfilePage: React.FC = () => {
  return (
    <div className="min-h-screen bg-white">
      <Banner />

      <Divider />

      <Experiences />

      <Divider />

      <ProjectGrid />
    </div>
  );
};

export default ProfilePage;